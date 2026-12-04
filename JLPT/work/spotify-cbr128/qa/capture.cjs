const {chromium} = require(process.env.JLPT_PLAYWRIGHT);
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');

const dataDir = process.env.JLPT_DEPLOYED_BUNDLE;
const sourceDir = process.env.JLPT_SOURCE;
const readJson = (filename) => JSON.parse(fs.readFileSync(filename, 'utf8'));
const catalog = readJson(path.join(dataDir, 'catalog.json'));
const inventory = new Map(readJson(process.env.JLPT_CODEC_INVENTORY).map(entry => [entry.exam, entry]));
const exams = catalog.packages.flatMap(entry => {
  const exam = readJson(path.join(dataDir, entry.path));
  const audio = exam.masterAudio;
  if (!audio?.rss?.enclosureUrl) return [];
  const label = entry.path.split('/')[1];
  const checkedFile = inventory.get(label);
  if (!checkedFile?.localShaMatches || !checkedFile.headMatches) throw Error('Audio identity mismatched for ' + label);
  const asset = exam.assets.find(e => e.assetId === audio.assetId);
  const referenceFile = path.join(sourceDir,asset.path);
  const file = path.join(__dirname,'..',label.replace(/-r[0-9]+$/,'-CBR128')+'.mp3');
  const cues = exam.annotations.audioSegments.filter(cue => cue.role === 'question').sort((a,b) => a.startMs-b.startMs);
  const last = cues.length - 1;
  const samples = [0,Math.floor(last/2),last].map(i => ({ kind:'question', number:i+1, ...cues[i] }));
  const mondais = exam.annotations.audioSegments.filter(cue => cue.role === 'mondai').sort((a,b) => a.startMs-b.startMs);
  const middle = Math.floor(mondais.length/2);
  samples.push({ kind:'mondai', number:middle+1, ...mondais[middle] });
  return [{label, file, referenceFile, durationMs:audio.durationMs, format:'CBR128', samples}];
});
const rank = {N1:1,N2:2,N3:3,N4:4,N5:5};
exams.sort((a,b) => rank[a.label.split('-')[1]]-rank[b.label.split('-')[1]]);

const server = http.createServer((req,res)=>{
  const url = new URL(req.url,'http://localhost');
  if (url.pathname === '/') return res.writeHead(200,{'Content-Type':'text/html'}).end('<html><body>JLPT seek audit</body></html>');
  const fileMatch = /^\/audio\/([0-9]+)$/.exec(url.pathname);
  if (!fileMatch || !exams[Number(fileMatch[1])]) return res.writeHead(404).end();
  const {file} = exams[Number(fileMatch[1])]; const size=fs.statSync(file).size;
  const range = /^bytes=([0-9]+)-([0-9]*)$/.exec(req.headers.range ?? '');
  const start = range ? Number(range[1]) : 0;
  const end = range?.[2] ? Math.min(Number(range[2]),size-1) : size-1;
  if (end < start) return res.writeHead(416,{'Content-Range':'bytes */'+size}).end();
  const headers = {'Accept-Ranges':'bytes','Content-Type':'audio/mpeg','Content-Length':end-start+1};
  if (range) headers['Content-Range'] = 'bytes '+start+'-'+end+'/'+size;
  res.writeHead(range ? 206 : 200, headers);
  const handle = fs.createReadStream(file,{start,end});
  res.on('close',()=>handle.destroy());
  handle.on('error',()=>res.destroy());
  handle.pipe(res);
});

async function capture(page, mediaPath, seconds, length) {
  return page.evaluate(async ({ mediaPath, seconds, length }) => {
    const audio = new Audio();
    audio.preload = 'metadata';
    document.body.append(audio);
    const timeout = (label) => new Promise((_,reject) => setTimeout(() => reject(Error(label)), 12000));
    const event = type => Promise.race([
      new Promise((resolve,reject) => {
        audio.addEventListener(type, resolve, {once:true});
        audio.addEventListener('error',()=>reject(Error('Media error '+audio.error?.code)),{once:true});
      }), timeout(type),
    ]);
    const ctx = new AudioContext({sampleRate:8000});
    await ctx.resume();
    const source = ctx.createMediaElementSource(audio);
    const processor = ctx.createScriptProcessor(512,1,1);
    source.connect(processor);
    processor.connect(ctx.destination);
    try {
      const metadata = event('loadedmetadata');
      audio.src = mediaPath;
      audio.load();
      await metadata;
      const landed = event('seeked');
      audio.currentTime = seconds;
      await landed;
      const seek = audio.currentTime;
      const duration = audio.duration;
      const pcm = [];
      const recorded = new Promise(resolve => {
        processor.onaudioprocess = e => {
          if (!audio.paused) {
            pcm.push(...e.inputBuffer.getChannelData(0));
            if (pcm.length >= length) resolve();
          }
        };
        audio.addEventListener('ended',resolve,{once:true});
      });
      await audio.play();
      await Promise.race([recorded,timeout('PCM capture')]);
      return { seek,duration,pcm };
    } finally {
      audio.pause();
      audio.removeAttribute('src');
      audio.load();
      audio.remove();
      await ctx.close();
    }
  }, {mediaPath, seconds, length});
}

(async()=>{
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  const home = 'http://127.0.0.1:'+server.address().port;
  const browser = await chromium.launch({
    executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',
    args:['--autoplay-policy=no-user-gesture-required'],
  });
  const output = path.join(__dirname,'capture');
  fs.mkdirSync(output,{recursive:true});
  let cursor=0, finished=0;
  try {
    await Promise.all(Array.from({length:12},async()=>{
      const page = await browser.newPage();
      await page.goto(home);
      try {
        while (cursor < exams.length) {
          const index = cursor++;
          const entry = exams[index];
          const readyUntil=Date.now()+10*60*1000;
          while(!fs.existsSync(entry.file)&&Date.now()<readyUntil) await new Promise(r=>setTimeout(r,1000));
          if(!fs.existsSync(entry.file)) throw Error('Encoding unavailable: '+entry.file);
          const resultFile = path.join(output,entry.label+'.json');
          if (fs.existsSync(resultFile)) { finished++; continue; }
          const report = {...entry,samples:[]};
          for (const [i,cue] of entry.samples.entries()) {
            const sampleFile = entry.label+'-'+i+'.f32';
            const expected = cue.startMs/1000;
            try {
              const r = await capture(page,'/audio/'+index+'?trial='+i,expected,30000);
              fs.writeFileSync(path.join(output,sampleFile),Buffer.from(new Float32Array(r.pcm).buffer));
              report.samples.push({...cue,seek:r.seek,browserDuration:r.duration,sampleFile});
            } catch (error) {
              report.samples.push({...cue,error:error.message});
            }
          }
          fs.writeFileSync(resultFile,JSON.stringify(report));
          console.log(++finished+'/'+exams.length,entry.label,entry.format,report.samples.filter(r=>r.sampleFile).length+'/4');
        }
      } finally { await page.close(); }
    }));
  } finally {
    await browser.close();
    server.close();
  }
})().catch(error=>{console.error(error);process.exitCode=1;server.close()});

