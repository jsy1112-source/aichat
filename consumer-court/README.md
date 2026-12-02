# 소비 재판소
GitHub 저장소 루트에 이 폴더의 파일들을 업로드하세요. GitHub Pages는 서버 API를 실행하지 못하므로 Vercel에서 저장소를 Import하고 Framework Preset은 Other로 지정합니다. Environment Variables에 GROQ_API_KEY를 추가하고 Deploy하세요. 선택적으로 GROQ_MODEL을 설정할 수 있습니다 (기본 openai/gpt-oss-120b). API 키는 GitHub에 올리지 마세요.
로컬 실행: Node.js 설치 후 `npx vercel dev` (Vercel 로그인 및 프로젝트 연결 필요). 환경변수는 Vercel에서 설정하거나 로컬 .env.local에 저장하세요. 공개 배포 시 API 비용 및 남용 방지를 위해 인증과 요청 제한을 추가하세요. 대화는 브라우저 메모리에만 유지되며 새로고침 시 사라집니다. 사용자 입력은 응답 생성을 위해 Groq에 전송됩니다.
