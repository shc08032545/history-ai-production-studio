import enquirer from 'enquirer';
import { spawnSync } from 'child_process';
import path from 'path';
import { fileURLToPath } from 'url';

const { prompt } = enquirer;
const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const STYLES = [
  'Epic Cinematic (แนวสงคราม/ฮึกเหิม, สเกลใหญ่)',
  'Mystery & Conspiracy (แนวลึกลับ/สืบสวน/ทฤษฎีสมคบคิด)',
  'POV First-Person (แนวสวมบทบาท/เล่าจากมุมมองคนในอดีต)',
  'Myth-Buster / EduTainment (แนวหักล้างความเชื่อ/สาระกระชับ)',
  'Tragic & Melancholic (แนวดราม่า/โศกนาฏกรรม/สะเทือนอารมณ์)',
  'Time-Traveler / Alternate History (แนวสมมติ/ถ้าหากว่า.../ย้อนเวลา)'
];

const ENGINES = [
  '8s per Scene (20 Scenes x 8s = 160s — Veo 3.1 / Kling / Runway)',
  '10s per Scene (20 Scenes x 10s = 200s — Omni Flash / Seedance 2.0 / Sora)'
];

// Characters not allowed in Windows/cross-platform folder names
const INVALID_PATH_CHARS = /[<>:"/\\|?*]/g;

async function main() {
  console.log('Antigravity History AI Production Studio — CLI Launcher\n');

  const answers = await prompt([
    {
      type: 'input',
      name: 'topic',
      message: 'กรุณาใส่หัวข้อประวัติศาสตร์ที่ต้องการสร้าง (เช่น มองโกลบุกแบกแดด EP.1):'
    },
    {
      type: 'select',
      name: 'style',
      message: 'กรุณาเลือกสไตล์การเล่าเรื่อง:',
      choices: STYLES
    },
    {
      type: 'select',
      name: 'engine',
      message: 'กรุณาเลือก Engine เป้าหมาย:',
      choices: ENGINES
    }
  ]);

  const { topic, style, engine } = answers;
  if (!topic || !topic.trim()) {
    console.error('Error: กรุณาระบุหัวข้อก่อนดำเนินการ');
    process.exit(1);
  }

  const folderName = topic
    .trim()
    .replace(INVALID_PATH_CHARS, '')
    .replace(/\s+/g, '_');

  const baseOutputDir = process.env.HISTORY_OUTPUT_DIR
    ? path.resolve(process.env.HISTORY_OUTPUT_DIR)
    : path.resolve(__dirname, '..', 'outputs', 'history_prompts');

  const outputPath = path.join(baseOutputDir, folderName);

  console.log(`\nกำลังสั่งการ Antigravity (agy) สำหรับเรื่อง "${topic}"...`);
  console.log(`สไตล์: ${style}`);
  console.log(`Engine: ${engine}`);
  console.log(`โฟลเดอร์ปลายทาง: ${outputPath}\n`);

  const agyPrompt = [
    `ทำสารคดีประวัติศาสตร์เรื่อง "${topic}" สไตล์ "${style}" แบบ 20 ฉากตามคำพูด (${engine})`,
    `ให้เริ่มจาก Pre-Flight Plan Check (ตรวจข้อเท็จจริงทางประวัติศาสตร์และวางโครง 20 ฉากตามคำพูดก่อนสร้างไฟล์)`,
    `และเมื่อได้รับอนุมัติ ให้สร้างครบทั้ง 11 ไฟล์มาตรฐาน (SCENE 01–20) ตามสกิล history-script-generator`,
    `บันทึกลงในโฟลเดอร์ ${outputPath}`
  ].join(' ');

  const result = spawnSync('agy', ['-p', agyPrompt], {
    stdio: 'inherit',
    shell: true
  });

  if (result.error) {
    console.error('\nError calling agy CLI:', result.error.message);
    process.exit(1);
  }
  console.log('\nAntigravity ดำเนินการเสร็จสิ้น!');
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
