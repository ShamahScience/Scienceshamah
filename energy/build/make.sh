set -e
cd "$(dirname "$0")"
node build.js
rm -rf u && mkdir u && (cd u && unzip -q ../raw.pptx)
python3 post.py
rm -f lesson.pptx && (cd u && zip -qXr ../lesson.pptx '[Content_Types].xml' _rels docProps ppt)
NODE_PATH=$PWD/node_modules node -e "const {applyTheme}=require('/root/.claude/skills/synced/eee5607a-cee3-4438-a82f-eabe29e012fc_ee537774-4764-45c3-bec0-37d9da460347/pptx/scripts/apply_theme.js');applyTheme('lesson.pptx',{name:'Energy',headFontFace:'Arial',bodyFontFace:'Arial',colors:{dk1:'2A2440',lt1:'FFFFFF',dk2:'5B2E83',lt2:'FFF8EE',accent1:'13807F',accent2:'5B2E83',accent3:'D9661F',accent4:'D99A00',accent5:'2E8B4F',accent6:'C23B4E',hlink:'2370B5',folHlink:'5B2E83'}}).then(()=>console.log('theme ok'))"
python3 /root/.claude/skills/synced/eee5607a-cee3-4438-a82f-eabe29e012fc_ee537774-4764-45c3-bec0-37d9da460347/pptx/scripts/office/validate.py lesson.pptx | tail -4
