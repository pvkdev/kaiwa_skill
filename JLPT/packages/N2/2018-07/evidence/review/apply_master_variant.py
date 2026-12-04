"""N2 July 2018: bind scripts and grading to the recording that Harumi plays."""
import hashlib,html,json,os,re,shutil,sys,tempfile
from pathlib import Path
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home.parents[1]))
from dual_asr_evidence import read,sha
from refresh_release_prep_index import write,verify,check_package,ROOT

old=home/'release-prep-r13';dest=home/'release-prep-r14';rel=Path('packages/N2/2018-07/package.json')
pkg=read(old/rel);original_sha=sha(old/rel)
assert original_sha.startswith('8942d21caeff')
pairs=read(home/'master-variant-ja-vi.json')
for number,japanese,vietnamese in [('16','３．そう？','3. Vậy sao?'),('18','２．すみません、だめなんですね。','2. Xin lỗi, vậy là không được chụp ạ.')]:
    if number=='16':
        pairs[number][-1:]=[[japanese,vietnamese],['ありがとう。','Cảm ơn nhé.']]
nodes={n['nodeId']:n for n in pkg['annotations']['nodes']}
answers={a['questionId']:a for a in pkg['annotations']['answers']}
questions={int(nodes[q['id']]['locator'][3:]):q for m in pkg['content']['choukai']['mondais'] for b in m['blocks'] for q in b['questions']}
source=next(s for s in pkg['sources'] if s['sourceId']=='listening')
master=next(s for s in pkg['sources'] if s['sourceId']=='master')
sid='master-form-201807-m4-m5';wsid='published-key-201807'
windows=home/'audio-recognition'/'k2-windows-8942d21caeff-12.json';acoustic=read(windows)
assert acoustic['masterSha']==master['sha256'] and acoustic['packageSha']==original_sha
double=home/'audio-recognition'/'dual-evidence-8942d21caeff.json';assert read(double)['masterSha']==master['sha256']
other=home/'source-check'/'learnwithsubs-201807.html'
page=re.sub(r'<rt[^>]*>.*?</rt>','',other.read_text('utf8'),flags=re.S)
plain=' '.join(html.unescape(re.sub('<[^>]+>',' ',page)).split())
assert re.search(r'Question 10 即時応答.{0,150}Correct answer: 2\s+2設備もよければ文句ないのにね',plain)
notes={
16:'Trong bản ghi, người nói khen phần thuyết trình hôm qua. Người được khen đáp 「そう？ ありがとう。」, tức “Vậy sao? Cảm ơn nhé.” Chọn 3.',
20:'Người nói với trưởng phòng rằng mình đã nhận dẫn dắt dự án nên sẽ làm đến nơi đến chốn. Trưởng phòng đáp 「うん、期待してるからね」, nghĩa là “Ừ, tôi trông cậy vào cậu đấy.” Chọn 2.',
25:'Chấm theo audio của đề này: đáp án 2. Người nói dùng 設備はともかく để gác chuyện cơ sở vật chất sang một bên, rồi khen riêng dịch vụ. Câu đáp 設備もよければ文句ないのにね (“Giá mà cơ sở vật chất cũng tốt thì chẳng còn gì để chê”) nối đúng ý. Lời giải VNJPClub đi với một bản thoại khác, trong đó cả hai đều được khen.'}
prev={};provenance={}
for s,items in pairs.items():
    num=int(s);q=questions[num];uid=q['id'];scripts=q['jlptListenScript'];before=scripts['scriptJaMd']
    rows=[dict(ja=j,vi=v) for j,v in items];append=num in (27,28)
    prev[uid]=before
    if append:
        assert before.rstrip().endswith('か。')
        for text,side in (('scriptJaMd','ja'),('scriptViMd','vi')):scripts[text]+='\n'+'\n'.join(r[side] for r in rows)
        pkg['annotations']['sentencePairs'][uid].extend(rows)
    else:
        characterRows=pkg['annotations']['sentencePairs'][uid]
        scripts.update(scriptJaMd='\n'.join(r['ja'] for r in rows),scriptViMd='\n'.join(r['vi'] for r in rows))
        characterRows[:]=rows
    if num in notes:
        q['vocabNotes']=notes[num]
        pkg['review']['issues'].append(dict(code='SOURCE_EXPLANATION_NOTE',severity='warning',targetId=uid,message='Lời giải HTML thuộc bản thoại khác; cần kiểm ghi chú bám audio trên summary.'))
    provenance[uid]=dict(locator=nodes[uid]['locator'],originalJa=before,originalKey=answers[uid]['sourceChoiceId'],correctKey='b' if num==25 else q['correctChoiceId'],originalExplanation=q['explanation'],rows=rows)
    if num==25:
        assert q['correctChoiceId']==answers[uid]['sourceChoiceId']=='a'
        q['correctChoiceId']='b'
        answers[uid].update(sourceChoiceId='b',resolvedChoiceId='b',sourceId=sid,note='Bản HTML đánh 1. Audio master và đáp án đối chiếu của bản thu đánh 2 (問題4・10番). Hai nguồn được lưu độc lập trong gói.')
with tempfile.TemporaryDirectory(dir=home) as tmp:
    stage=Path(tmp)/'stage'
    shutil.copytree(old,stage,copy_function=lambda src,dst:shutil.copyfile(src,dst) if str(src).endswith('.json') else os.link(src,dst),ignore=shutil.ignore_patterns('pilot-upload','checkpoint.md'))
    witness=stage/'editorial'/'201807-recorded-key.html';shutil.copyfile(other,witness)
    proof=stage/'editorial'/f'{sid}.json'
    write(proof,dict(parentSha=original_sha,masterSha=master['sha256'],acousticEngines=read(double)['engines'],scopedK2Sha=sha(windows),publisherKeySha=sha(witness),sourceVariant='VNJPClub HTML',recordedVariant='local Spotify master',questions=provenance))
    for sourceId,f,url,note in [(sid,proof,None,'Đối chiếu bản thu đang phát với bản gốc VNJPClub. Giữ khóa và lời giải HTML trong hồ sơ từng câu.'),(wsid,witness,'https://learnwithsubs.uk/en/jlpt/n2/2018-07/listening','Khóa đối chiếu của bản thu, M4 câu 10 (câu nghe 25).')]:
        pkg['sources'].append(dict(sourceId=sourceId,kind='local',url=url,localPath=f.relative_to(stage).as_posix(),sha256=sha(f),capturedAt=None,status='available',note=note))
    registry=ROOT/'tools/reviewed-text-corrections.json';reg=read(registry);rules=reg.setdefault(pkg['packageId'],{});hx=lambda v:hashlib.sha256(v.encode()).hexdigest()
    for qid,v in provenance.items():
        n=int(v['locator'][3:]);q=questions[n];ja=q['jlptListenScript']['scriptJaMd'];original=prev[qid];rule=rules.setdefault(qid,{})
        rule['script']=dict(section='listening',locator=v['locator'],captureSha256=source['sha256'],supplementSourceId=sid,supplementSha256=sha(proof),beforeSha256=hx(original),afterSha256=hx(ja))
        if n in (27,28):rule['script']['spokenInsertion']=dict(at=len(original),text=ja[len(original):])
        else:rule['script']['spokenReplacements']=[[original,ja]]
        for ptr in ['/jlptListenScript/scriptJaMd','/jlptListenScript/scriptViMd']+(['/vocabNotes'] if n in notes else []):
            existing=next((f for f in pkg['annotations']['fields'] if f['targetId']==qid and f['fieldPointer']==ptr),None)
            field=dict(targetId=qid,fieldPointer=ptr,origin='ai',sourceId=sid,runId=sid,model='Codex',skillVersion='jlpt-exam-editorial-1.3',inputSha256=sha(proof),reviewStatus='pending',note='Đối chiếu theo bản thu gốc đang dùng trên Harumi.')
            if existing is None:pkg['annotations']['fields'].append(field)
            else:existing.update(field)
        if n==25:
            rule['supplementAnswer']=dict(sourceId=sid,sha256=sha(proof),captureSha256=source['sha256'],locator=v['locator'],key='b',capturedVariantKey='a',masterSha256=master['sha256'],keyWitnessId=wsid,keyWitnessSha256=sha(witness))
    write(registry,reg)
    pkg['revision']=14;write(stage/rel,pkg)
    verify(pkg,stage);check_package(pkg,stage,False)
    (stage/'checkpoint.md').write_text(f'# N2 2018-07 r14\n\nSHA-256 {sha(stage/rel)}. Câu nghe 16–26 theo lời thực nghe, câu 27–28 thêm tám lựa chọn được đọc. Khóa 25 đổi từ 1 (bản HTML) sang 2 (bản audio) và có ghi chú ngay tại câu; lời giải VNJPClub giữ nguyên. Đã so capture và validator.\n','utf8')
    stage.rename(dest)
print(sha(dest/rel))
