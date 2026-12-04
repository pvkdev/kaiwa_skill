import os, pathlib, secrets, socket, subprocess, tempfile
pg=pathlib.Path(os.environ['ProgramFiles'])/'PostgreSQL/18/bin'
sdk=pathlib.Path(os.environ['TEMP'])/'harumi-jlpt-dotnet9-fast'
with tempfile.TemporaryDirectory(prefix='jlpt-cbr-tests-') as temp:
 d=pathlib.Path(temp)
 key=secrets.token_hex(16); pw=d/'pw';pw.write_text(key)
 with socket.socket() as s: s.bind(('127.0.0.1',0));port=s.getsockname()[1]
 subprocess.run([pg/'initdb.exe','-D',d/'pg','-U','tester','--auth=scram-sha-256','--pwfile',pw,'--encoding=UTF8','--no-locale'],check=True,stdout=subprocess.DEVNULL)
 ctl=[pg/'pg_ctl.exe','-D',d/'pg'];subprocess.run(ctl+['-l',d/'pglog','-o',f'-p {port} -h 127.0.0.1','-w','start'],check=True)
 env=dict(os.environ,DOTNET_ROOT=str(sdk),HARUMI_JLPT_TEST_POSTGRES=f'Host=127.0.0.1;Port={port};Database=postgres;Username=tester;Password={key}')
 try:
  subprocess.run([sdk/'dotnet.exe','test','backend/tests/Harumi.Exam.Tests','--no-restore','--filter','FullyQualifiedName~SpotifyAudioMigration','-v:q','--logger','console;verbosity=normal'],env=env,check=True)
 finally:
  subprocess.run(ctl+['-m','fast','-w','stop'],check=True)

