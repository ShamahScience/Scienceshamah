import re, glob, os, shutil, subprocess
shutil.rmtree('qa', ignore_errors=True); os.makedirs('qa/fin'); os.makedirs('qa/ini')
shutil.rmtree('u2', ignore_errors=True); shutil.copytree('u', 'u2')
for f in glob.glob('u2/ppt/slides/slide*.xml'):
    x = open(f, encoding='utf8').read()
    x = re.sub(r'<p:(sp|pic)>(?:(?!</p:\1>).)*?name="(?:tgt|wipe|seq):.*?</p:\1>', '', x, flags=re.S)
    open(f, 'w', encoding='utf8').write(x)
subprocess.run("cd u2 && rm -f ../ini.pptx && zip -qXr ../ini.pptx '[Content_Types].xml' _rels docProps ppt", shell=True, check=True)
for n, src in (('fin', 'lesson.pptx'), ('ini', 'ini.pptx')):
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', 'qa/' + n, src], capture_output=True)
    pdf = 'qa/%s/%s.pdf' % (n, src[:-5])
    subprocess.run(['pdftoppm', '-r', '50', '-png', pdf, 'qa/%s/s' % n], check=True)
print(len(glob.glob('qa/fin/*.png')), len(glob.glob('qa/ini/*.png')))
