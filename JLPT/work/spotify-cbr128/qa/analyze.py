import collections
import concurrent.futures
import json
import pathlib
import subprocess
import time
import numpy as np

ROOT = pathlib.Path(__file__).parent
RATE = 8000
TOLERANCE = 0.2
SCORE_THRESHOLD = 0.78

def correlate(needle, haystack):
    if len(haystack) < len(needle):
        return None
    size = 1 << (len(haystack)+len(needle)-1).bit_length()
    corr = np.fft.irfft(np.fft.rfft(haystack,size)*np.fft.rfft(needle[::-1],size),size)[len(needle)-1:len(haystack)]
    cumulative = np.r_[0.,np.cumsum(haystack**2,dtype=np.float64)]
    denom = np.linalg.norm(needle)*np.sqrt(np.maximum(cumulative[len(needle):]-cumulative[:-len(needle)],1e-12))
    values = np.clip(corr/denom,-1,1)
    at = int(np.argmax(values))
    return at,float(values[at])

def match(expected, capture, pcm):
    samples = np.fromfile(capture,dtype='<f4')
    if len(samples) < RATE:
        return {'state':'too_short'}
    candidates = []
    for start in (0,4000,8000,12000,16000,20000):
        block = samples[start:start+12000]
        if len(block) == 12000:
            candidates.append((float(np.linalg.norm(block)), start, block))
    candidates.sort(key=lambda a:a[0],reverse=True)
    if not candidates or candidates[0][0] < 0.1:
        return {'state':'insufficient_sound'}
    for search in (1,110):
        results = []
        for power,start,block in candidates[:2]:
            if power < 0.1:
                continue
            target = round(expected*RATE)+start
            lo = max(0,target-search*RATE)
            hi = min(len(pcm),target+search*RATE+len(block))
            found = correlate(block,pcm[lo:hi])
            if found is not None:
                offset,score = found
                actual = (lo+offset-start)/RATE
                results.append((score,actual))
        if results:
            score,actual = max(results)
            if score >= SCORE_THRESHOLD:
                if abs(actual-expected)>TOLERANCE and len(results)>1 and all(s>=SCORE_THRESHOLD for s,_ in results) and abs(results[0][1]-results[1][1])>0.25:
                    return {'state':'ambiguous_match','score':round(score,4)}
                return {'state':'drift' if abs(actual-expected)>TOLERANCE else 'matched',
                    'actualMs':round(actual*1000),'errorMs':round((actual-expected)*1000),'score':round(score,4)}
    result = max(results,default=(0,0))[0]
    return {'state':'low_correlation','score':round(result,4)}

def analyze(filename):
    entry = json.loads(filename.read_bytes())
    pcm = np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-i',entry['referenceFile'],'-map','0:a:0','-ac','1','-ar',str(RATE),'-f','f32le','-']),dtype='<f4')
    for sample in entry['samples']:
        if not sample.get('sampleFile'):
            sample['state'] = 'browser_error'
            continue
        sample.update(match(sample['startMs']/1000,ROOT/'capture'/sample['sampleFile'],pcm))
    entry.pop('file',None)
    return entry

results = []
seen = set()
wait_until = time.monotonic()+15*60
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    while len(results)<111:
        new = sorted(set((ROOT/'capture').glob('*.json'))-seen)
        if not new:
            if time.monotonic()>wait_until:
                raise TimeoutError('Capture incomplete')
            time.sleep(2)
            continue
        for filename, result in zip(new,pool.map(analyze,new)):
            seen.add(filename)
            results.append(result)
            states=collections.Counter(x['state'] for x in result['samples'])
            print(len(results),result['label'],result['format'],dict(states),flush=True)
        (ROOT/'results.json').write_text(json.dumps(sorted(results,key=lambda d:d['label']),indent=2),encoding='utf-8')
print('Summary',collections.Counter((r['format'],s['state']) for r in results for s in r['samples']))

