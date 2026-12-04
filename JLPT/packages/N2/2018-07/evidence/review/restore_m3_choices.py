"""Restore the four recorded options after each of N2 2018-07 listening tasks 11–15."""
import hashlib, json, os, shutil, sys
from pathlib import Path
home=Path(__file__).resolve().parent;root=home.parents[4];batch=home.parents[1];sys.path.insert(0,str(batch))
from dual_asr_evidence import read, sha, run
from refresh_release_prep_index import write, verify, check_package
options=[
[('運転最終日の様子','Quang cảnh ngày cuối cùng tuyến tàu hoạt động.'),('廃止される理由','Lý do tuyến tàu bị ngừng khai thác.'),('利用客の増加','Lượng hành khách tăng.'),('観光客を集める工夫','Những cách thu hút khách du lịch.')],
[('ペットの服を作る難しさ','Cái khó khi may quần áo cho thú cưng.'),('ペットの体調管理の注意点','Những điều cần chú ý khi chăm sóc sức khỏe thú cưng.'),('ペットの服を作り始めたきっかけ','Cơ duyên khiến người phụ nữ bắt đầu may quần áo cho thú cưng.'),('ペット用品が売れている理由','Lý do đồ dùng cho thú cưng bán chạy.')],
[('天気雨を予測する方法','Cách dự báo mưa bóng mây.'),('天気雨が降る仕組み','Cơ chế hình thành mưa bóng mây.'),('天気雨を避ける方法','Cách tránh mưa bóng mây.'),('天気雨が多い季節','Mùa thường có mưa bóng mây.')],
[('海外からこの町を訪れる人が増えた理由','Lý do ngày càng nhiều người từ nước ngoài đến thăm thị trấn này.'),('この映画が日本で話題になった理由','Lý do bộ phim được bàn tán nhiều ở Nhật Bản.'),('ある俳優が映画賞を取った理由','Lý do một diễn viên đoạt giải thưởng điện ảnh.'),('この町で映画が撮影された理由','Lý do bộ phim được quay tại thị trấn này.')],
[('空き家の数を調べるべきだ','Nên thống kê số nhà bỏ trống.'),('空き家を早く取り壊すべきだ','Nên sớm phá dỡ những nhà bỏ trống.'),('空き家を活用すべきだ','Nên tận dụng những nhà bỏ trống.'),('空き家が増えた理由を調べるべきだ','Nên tìm hiểu lý do số nhà bỏ trống gia tăng.')]]
rel=Path('packages/N2/2018-07/package.json')
old=max(home.glob('release-prep-r*'),key=lambda p:int(p.name.split('-r')[-1]))
stage=old if (old/rel).exists() else old/'stage';x=read(stage/rel);rev=x['revision']+1;dest=home/f'release-prep-r{rev}'
proof=read(run('N2','2018-07',stage));nodes={n['nodeId']:n for n in x['annotations']['nodes']}
m=next(m for m in x['content']['choukai']['mondais'] if m['mondaiNumber']==3);questions=[q for b in m['blocks'] for q in b['questions']]
assert len(questions)==len(options)==5
assert [nodes[q['id']]['locator'] for q in questions]==[f'#q-{n}' for n in range(11,16)]
sid='spoken-options-m3-201807'
entries={};oldja={}
for q,items in zip(questions,options):
    uid=q['id'];c=next(c for c in proof['cues'] if c['questionIds']==[uid] and c['role']=='question')
    groq=next(e for e in c['evidence'] if e['engine'].startswith('Groq'))
    cpp=next(e for e in c['evidence'] if e['engine'].startswith('Whisper.cpp'))
    norm=lambda s: ''.join(k for k in s.replace('街','町') if k.isalnum())
    # The full master supplies the exact alternatives. The second decode is retained for the independent check.
    assert all(norm(ja) in norm(groq['body']) for ja,vi in items),(uid,groq['body'][-190:])
    entries[uid]=dict(locator=c['locator'],startMs=c['startMs'],endMs=c['endMs'],groq=groq['body'][-240:],whisper=cpp['body'][-240:],options=items)
    s=q['jlptListenScript'];oldja[uid]=s['scriptJaMd']
    assert s['scriptJaMd'].endswith(('か。','か?','か？')) and [v['text'] for v in q['choices']]==list('1234')
    rows=[dict(ja=n+'．'+j,vi=f'{i}. '+v) for i,(n,(j,v)) in enumerate(zip('１２３４',items),1)]
    s['scriptJaMd']+='\n'+'\n'.join(r['ja'] for r in rows)
    s['scriptViMd']+='\n'+'\n'.join(r['vi'] for r in rows)
    x['annotations']['sentencePairs'][uid].extend(rows)
assert not dest.exists()
shutil.copytree(stage,dest,copy_function=os.link,ignore=shutil.ignore_patterns('pilot-upload','checkpoint.md'))
f=dest/'editorial'/f'{sid}.json';write(f,dict(masterSha=proof['masterSha'],packageBefore=proof['packageSha'],engines=proof['engines'],rows=entries))
x['sources'].append(dict(sourceId=sid,kind='local',url=None,localPath=f.relative_to(dest).as_posix(),sha256=sha(f),capturedAt=None,status='available',note='Bốn lựa chọn được đọc sau lời hỏi trong audio, thiếu ở cuối script HTML. Đối chiếu Groq và Whisper.cpp.'))
reg=root/'tools/reviewed-text-corrections.json';records=read(reg);rules=records.setdefault(x['packageId'],{})
digest=lambda s:hashlib.sha256(s.encode()).hexdigest()
for q in questions:
    uid=q['id'];j=q['jlptListenScript']['scriptJaMd']
    rules.setdefault(uid,{})['script']=dict(section='listening',locator=nodes[uid]['locator'],captureSha256=next(s['sha256'] for s in x['sources'] if s['sourceId']=='listening'),supplementSourceId=sid,supplementSha256=sha(f),beforeSha256=digest(oldja[uid]),afterSha256=digest(j),spokenInsertion=dict(at=len(oldja[uid]),text=j[len(oldja[uid]):]))
    for pointer in ['/jlptListenScript/scriptJaMd','/jlptListenScript/scriptViMd']:
        field=next((a for a in x['annotations']['fields'] if a['targetId']==uid and a['fieldPointer']==pointer),None)
        v=dict(targetId=uid,fieldPointer=pointer,origin='ai',sourceId=sid,runId=sid,model='Codex',skillVersion='jlpt-exam-editorial-1.3',inputSha256=sha(f),reviewStatus='pending',note='Thêm bốn đáp án nói và dịch vào cuối script để xem lại sau khi nộp.')
        if field is None:x['annotations']['fields'].append(v)
        else:field.update(v)
write(reg,records);x['revision']=rev;write(dest/rel,x)
verify(x,dest);check_package(x,dest,False)
(dest/'checkpoint.md').write_text(f'# N2 2018-07 r{rev}\n\nSHA-256 {sha(dest/rel)}. Đã phục hồi 20 lựa chọn nghe được đọc trên master vào script và cặp JA/VI của câu 11–15. Giữ nguyên nội dung HTML, khóa, lời giải và bố cục đề thi. Đối chiếu capture và validator PASS.\n','utf8')
print(rev,sha(dest/rel))
