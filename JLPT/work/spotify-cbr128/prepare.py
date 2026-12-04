import concurrent.futures
import hashlib
import json
import mmap
import os
from pathlib import Path
import shutil
import struct
import subprocess

ROOT = Path('D:/CODE/git/kaiwa_skill/JLPT')
BUNDLE = Path('D:/CODE/git/harumi/data/jlpt')
OUTPUT = ROOT / 'work/spotify-cbr128'
PILOTS = Path(os.environ['TEMP']) / 'harumi-timeline-pilot-2512'
PROVEN_FILES = {
    'JLPT-N1-2025-12-CBR128': '6aa01930fbda57af4736573861ae91cecb2a89581bf4b77dcbe2e3ee33794538',
    'JLPT-N3-2025-12-CBR128': 'ec1f141b838dcf548049243bf02ddb1f01d1c50d3af8223018a39b9d0a987c29',
}

def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def check_frames(path):
    with path.open('rb') as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as data:
        offset = 10 + sum(value << (7*i) for i,value in enumerate(reversed(data[6:10]))) if data[:3] == b'ID3' else 0
        info = offset+36
        if data[info:info+4] != b'Info':
            raise ValueError('Missing CBR Info header')
        flags,count,byte_count = struct.unpack_from('>III',data,info+4)
        if flags & 15 != 15 or byte_count != len(data)-offset:
            raise ValueError('Incomplete/mismatched Info header')
        frames=0
        while offset+4<=len(data):
            header = data[offset:offset+4]
            if header[0]!=255 or header[1]&254!=250 or header[2]&252!=144 or header[3]&192==192:
                raise ValueError(f'Unexpected frame at offset {offset}')
            frames+=1
            offset+=417+((header[2]>>1)&1)
        if offset!=len(data) or count!=frames-1:
            raise ValueError('MP3 frames or header count do not cover file')
        return round(count*1152*1000/44100), frames-1

def probe(path):
    report = json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','a:0',
        '-show_entries','stream=sample_rate,channels:format=duration','-of','json',str(path)]))
    return report['streams'][0], round(float(report['format']['duration'])*1000)

INVENTORY = {row['exam']: row for row in json.loads((ROOT/'work/evidence/timeline-audit/inventory-111.json').read_bytes())}

def prepare(entry):
    pkg=json.loads((BUNDLE/entry['path']).read_bytes())
    master=pkg.get('masterAudio')
    if not master:
        return None
    asset=next(a for a in pkg['assets'] if a['assetId']==master['assetId'])
    exam=pkg['exam']
    filename=f"JLPT-{exam['level']}-{exam['year']:04d}-{exam['month']:02d}-CBR128"
    source=ROOT/asset['path']
    output=OUTPUT/(filename+'.mp3')
    staged=output.with_suffix('.partial.mp3')
    if digest(source)!=asset['sha256']:
        raise ValueError(f'Unexpected original master for {filename}')
    if not output.exists():
        pilot=PILOTS/output.name
        if PROVEN_FILES.get(filename) and pilot.exists() and digest(pilot)==PROVEN_FILES[filename]:
            shutil.copyfile(pilot,staged)
        else:
            stream,_ = probe(source)
            already_cbr = set(INVENTORY[entry['path'].split('/')[1]]['allFrameRates']) == {'128'}
            base = ['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-threads','1',
                '-filter_threads','1','-i',str(source),'-map','0:a:0','-map_metadata','-1']
            tail = ['-write_xing','1','-id3v2_version','3',str(staged)]
            copied = already_cbr and stream['sample_rate'] == '44100' and stream['channels'] == 2
            if copied:
                subprocess.run(base+['-c:a','copy']+tail,check=True)
                try:
                    check_frames(staged)
                except ValueError:
                    copied = False
            if not copied:
                subprocess.run(base+['-c:a','libmp3lame','-compression_level','7','-b:a','128k','-ar','44100','-ac','2']+tail,check=True)
        check_frames(staged)
        staged.replace(output)
    _,frames=check_frames(output)
    _,duration=probe(output)
    min_duration=max(cue['endMs'] for cue in pkg['annotations']['audioSegments'])
    if duration<min_duration:
        raise ValueError(f'Normalized duration clips a cue for {filename}')
    sha=digest(output)
    print(f"{filename} verified, {frames} frames",flush=True)
    return dict(title=filename,file=output.name,packageId=entry['packageId'],packagePath=entry['path'],
        sourceSha256=asset['sha256'],durationMs=duration,previousDurationMs=master['durationMs'],
        oldEpisodeGuid=master['rss']['episodeGuid'],oldUrl=master['rss']['enclosureUrl'],
        sha256=sha,bytes=output.stat().st_size, frames=frames, existingPilot=sha==PROVEN_FILES.get(filename))

def main():
    entries=json.loads((BUNDLE/'catalog.json').read_bytes())['packages']
    entries.sort(key=lambda e: set(INVENTORY.get(e['path'].split('/')[1],{}).get('allFrameRates',{})) != {'128'})
    with concurrent.futures.ThreadPoolExecutor(max_workers=7) as pool:
        rows=[row for row in pool.map(prepare,entries) if row]
    if len(rows)!=111 or len({r['title'] for r in rows})!=111:
        raise ValueError(f'Expected 111 unique listening masters, got {len(rows)}')
    manifest={'format':'MP3 CBR 128k, 44100 Hz, stereo, Info header',
        'feed':'https://anchor.fm/s/10fd901c4/podcast/rss','entries':rows}
    (OUTPUT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    print(f'Complete: {len(rows)} files, {sum(r["bytes"] for r in rows)} bytes',flush=True)

if __name__ == '__main__':
    main()

