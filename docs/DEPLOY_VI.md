# HƯỚNG DẪN TRIỂN KHAI UAV NoiseLab v1.0.0

## 1. Bàn giao và yêu cầu

- Mã nguồn: `www/` là web build tĩnh hoàn chỉnh về mặt cấu trúc, không cần bundler hay máy chủ API; Node.js 22+ dùng cho server, kiểm thử và CLI.
- Android/iOS: cấu hình Capacitor 8, tạo project native trên máy phát triển. Chưa có APK/AAB/IPA đã ký. Chưa kiểm thử WebView hoặc App Store/Google Play. Tên package `vn.noiselab.uav` là lựa chọn mẫu, đổi sang ID duy nhất của bạn trước khi `cap add`.
- Giao diện tiếng Việt, responsive, light/dark; PWA offline sau khi cache thành công lần đầu. Không gửi audio lên server.
- Giới hạn: 0,25–20 s, 8–48 kHz (danh sách Fs cố định), 1–32 bậc hài, mono, dataset 1–50 mẫu ≤100 MB web / khoảng 24 MB native. Main thread chạy DSP đồng bộ; thử 1–5 s trên điện thoại trước. Cholesky dùng demo riêng 512 mẫu, không dùng cho tín hiệu dài.

## 2. Chạy trên máy tính (Windows/macOS/Linux)

Tải Node.js 22 LTS trở lên: https://nodejs.org/ . Giải nén, dùng Terminal/PowerShell:

```bash
cd UAV_NoiseLab
node --version
npm test
npm run build
npm start
```

Mở http://localhost:8000 (Chrome/Edge/Safari hiện đại). Dừng server bằng Ctrl+C. Nếu 8000 bận: Linux/macOS `PORT=8001 npm start`; PowerShell `$env:PORT=8001; npm start`. Không cần `npm install` cho bản web.

Nếu chỉ có Python: `python -m http.server 8000 --directory www` (Windows có thể dùng `py -m http.server 8000 --directory www`). Không mở bằng file:// vì JS modules và service worker yêu cầu origin thích hợp.

### Thí nghiệm đầu tiên

1. Chọn kịch bản chuyến bay tổng hợp, Fs=44100, 1–5 s, N=11, seed=42, Gaussian hồng hoặc PSD tùy chỉnh.
2. Chạy mô phỏng. Xem spectrogram và các đường tần số; chọn Spike/Background/Clean/Mixture, nghe với âm lượng thiết bị thấp.
3. Chọn Khử nhiễu & đánh giá; Practical; bấm So sánh 5 thuật toán. Thử Oracle để đối chiếu thông tin lý tưởng.
4. Dự án & xuất dữ liệu → ZIP. File WAV clean, spike, background, ego, mixture, recovered cùng cấu hình, thống kê, benchmark CSV và PNG. Recovered là thuật toán cuối trong benchmark.
5. Hiệu chỉnh: nhập bản ghi noise-only → Ước lượng PSD → Áp dụng → chạy mô phỏng lại. Nhập bản ghi kiểm chứng độc lập, so sánh PSD. Không dùng kết quả in-sample để khẳng định tổng quát hóa.
6. Dataset: chọn số mẫu và khoảng SNR, xuất ZIP. Kiểm tra metadata; không tự tách train/test nếu nguồn sạch trùng nhau.

## 3. Triển khai Web công khai

### Netlify (đơn giản nhất)

1. Tạo/đăng nhập tài khoản tại https://app.netlify.com/ .
2. Truy cập https://app.netlify.com/drop và kéo **thư mục `www`** (không phải toàn bộ mã nguồn/ZIP dự án) vào khu vực upload.
3. Mở URL `*.netlify.app` mà Netlify cấp. Thử mô phỏng, import/export, service worker.
4. Cập nhật: upload lại `www` vào chính project. Có thể nối repository GitHub riêng: publish directory `www`, không cần build command. File `netlify.toml` đã có cấu hình cho Git deployment. Không đưa các file âm thanh nghiên cứu riêng tư lên repository công khai.

Tài liệu: https://docs.netlify.com/deploy/create-deploys/

### GitHub Pages / static hosting khác

Tạo repo của bạn, commit toàn bộ mã nguồn. Dùng GitHub Actions/host để publish nội dung `www/` vào root của trang hoặc copy nội dung `www` sang branch publish (`gh-pages`) rồi cấu hình Pages publish root của branch đó. Assets dùng đường dẫn tương đối, phù hợp cả site theo subpath. Đảm bảo host trả MIME type JavaScript cho .mjs và hỗ trợ HTTPS. Không có backend cần cấu hình.

### Docker / máy chủ nghiên cứu

```bash
docker build -t uav-noiselab .
docker run --rm -p 8080:80 uav-noiselab
```

Mở http://localhost:8080. Nếu public, đặt sau HTTPS reverse proxy và quyền truy cập phù hợp; không expose debug server. Dockerfile chưa build thử ở môi trường này.

## 4. PWA — cài đặt trên điện thoại không cần App Store

Sau khi web được host HTTPS và đã truy cập online thành công:
- Android Chrome: menu ⋮ → Install app / Add to Home screen (tên tùy phiên bản).
- iPhone Safari: Share → Add to Home Screen (Thêm vào MH chính); nếu có tùy chọn Open as Web App, bật tùy chọn này.
- Thử tắt mạng rồi mở lại. Lần đầu phải tải xong cache. Hệ điều hành có thể dọn cache khi thiếu dung lượng; không dùng localStorage làm nơi lưu duy nhất các thí nghiệm quan trọng.
- Khi cập nhật file web, đổi tên CACHE trong `www/sw.js` (ví dụ `uav-noiselab-1.0.1`) trước khi deploy; sau đó đóng/mở lại ứng dụng.

## 5. Đóng gói Android / iOS (cross-platform Capacitor)

Chọn Capacitor 8 để chia sẻ một codebase Web; không chuyển sang Flutter hoặc React Native. `www` là webDir. Native project được sinh bằng CLI, không cần viết lại DSP. Xem yêu cầu phiên bản SDK/IDE cụ thể của Capacitor 8: https://capacitorjs.com/docs/v8/getting-started/environment-setup . Cần Node.js >=22. Android Studio + SDK/JDK tương thích; iOS cần macOS + Xcode tương thích. Các SDK/store rules có thể thay đổi.

Tại thư mục dự án (chỉ thực hiện sau khi web chạy tốt):

```bash
npm install @capacitor/core@8 @capacitor/android@8 @capacitor/ios@8
npm install @capacitor/filesystem@8 @capacitor/share@8
npm install -D @capacitor/cli@8
npx cap doctor
npm run build
```

`capacitor.config.json` đã có `appId`, `appName`, `webDir`. Đổi `appId` trước khi tạo native project. `npm install` sẽ tạo package-lock.json; lưu lockfile để tái lập bản build. Các plugin native dùng cache file và share sheet qua bridge, có nhánh fallback; bắt buộc kiểm thử việc xuất file trên thiết bị thật. Native giới hạn xuất file 25 MB do bridge base64, ZIP batch giới hạn xấp xỉ 24 MB. Có thể chuyển sang web để xuất dataset lớn hơn. Native wrapper không dùng service worker.

### Android

1. Cài Android Studio và Android SDK/JDK theo tài liệu Capacitor 8. Thiết lập emulator hoặc bật Developer options + USB debugging trên Android.
2. Tại terminal:

```bash
npx cap add android
npx cap sync android
npx cap open android
```

3. Android Studio: đợi Gradle sync; chọn thiết bị; nhấn Run ▶. Kiểm tra mô phỏng, phát âm thanh, input audio, Share/Save WAV và ZIP, offline, xoay màn hình, giới hạn bộ nhớ.
4. Build debug APK: từ root `cd android` rồi `./gradlew assembleDebug` (Windows: `gradlew.bat assembleDebug`). Thường nằm tại `android/app/build/outputs/apk/debug/app-debug.apk` tính từ root.
5. Phát hành: Android Studio → Build → Generate Signed App Bundle / APK → Android App Bundle (AAB) → tạo/ chọn keystore → release. Giữ keystore riêng tư, không commit. Upload AAB lên Google Play Console, thiết lập policy/data safety, testing, app listing và yêu cầu target SDK hiện hành. Không dùng debug APK làm bản store.

### iOS

1. Dùng máy Mac có Xcode tương thích, cài command-line tools, Apple ID; Apple Developer Program để phân phối App Store/TestFlight.
2. Tại terminal:

```bash
npx cap add ios
npx cap sync ios
npx cap open ios
```

3. Trong Xcode chọn App target → Signing & Capabilities → chọn Team, Bundle Identifier duy nhất, simulator hoặc thiết bị. Run ▶.
4. Kiểm tra các tính năng như Android, đặc biệt audio playback, file picker và share sheet. Bổ sung `PrivacyInfo.xcprivacy` theo tài liệu Filesystem plugin và yêu cầu Apple về required reason API trước khi phát hành: https://capacitorjs.com/docs/v8/apis/filesystem . Không tuyên bố đã tuân thủ App Store trước khi kiểm tra.
5. Khi chạy ổn: Product → Archive → Distribute App → App Store Connect / TestFlight, kiểm tra thông tin quyền riêng tư, ký số, icon/screenshot và các yêu cầu review. Không thể build IPA ký hợp lệ trên Windows hoặc nếu thiếu chứng chỉ/team.

### Cập nhật cross-platform

Sửa `www/`, tăng phiên bản/caching phù hợp, rồi:

```bash
npm run build
npx cap sync android
npx cap sync ios
```

Chạy lại trong IDE. Không gọi `cap add` mỗi lần cập nhật. Nếu muốn branding native, dùng icon `www/icon-512.png` làm tham khảo và cấu hình App Icons/adaptive icons trong IDE; file PWA không tự thành icon native. Tài liệu: https://capacitorjs.com/docs/v8/basics/workflow ; https://capacitorjs.com/docs/v8/apis/share .

## 6. Kiểm thử / xác minh

- `npm test` — 11 tests DSP đã chạy thành công với Node 22.16.0.
- `npm run build` — kiểm tra các file web bắt buộc, không biên dịch; `node --check www/app.mjs`, `charts.mjs`, `sw.js` đã qua.
- `node scripts/experiment.mjs examples/demo.json experiment.zip` — chạy CLI tạo kết quả WAV/JSON/CSV. ZIP demo đã được kiểm tra CRC. Kết quả chỉ có giá trị cho cấu hình demo, không phải số liệu UAV thực.
- Smoke test tùy chọn: `pip install playwright`; cài Chromium (hoặc `playwright install chromium`, dùng executable tương ứng); `npm start` ở terminal khác; `python tests/browser_smoke.py`. Mặc định script dùng `/usr/bin/chromium`, đặt biến `CHROMIUM_PATH` thành đường dẫn trình duyệt thực tế trên hệ điều hành của bạn. Script chưa hoàn tất trong môi trường bàn giao vì Chromium chặn cả localhost và 127.0.0.1 theo policy. Không thay đổi policy của môi trường bị quản lý để chạy test.
- Test manual: mỗi màn hình; tất cả input và các chế độ; SNR mục tiêu, alias guard, seed, file ZIP có thể mở; 5 thuật toán cả hai mode; import audio; dataset; offline sau khi tải; mobile layout. Kiểm tra UI native riêng và chạy nhiều cấu hình dài/hài lớn.

## 7. Troubleshooting

| Hiện tượng | Xử lý |
|---|---|
| Không tải được giao diện | Mở qua localhost HTTP/HTTPS, không mở file://; kiểm tra console và MIME .mjs |
| Tần số vượt Nyquist | Giảm RPM/số hài/f0/k, hoặc tăng Fs; điều kiện f < Fs/2 |
| Cholesky quá lớn | Dùng FFT spectral shaping; nút demo Cholesky 512 mẫu riêng |
| Không có SNR/SI-SDR | Chế độ noise-only không có clean; chọn synthetic hoặc upload |
| Không nghe audio | Bấm nút Play sau thao tác người dùng, kiểm tra loa/âm lượng; thử WAV |
| File export native không hoạt động | Cài/sync Filesystem + Share; kiểm tra giới hạn file và quyền riêng tư; nếu cần dùng PWA |
| UI chậm / thiếu RAM | Giảm duration, Fs, overlap, số rotor/hài và batch count; dùng desktop |
| Cache bản cũ | Tăng CACHE version, deploy lại; đóng/mở trang; xóa cache ứng dụng khi cần |

## 8. Các phần cần phát triển sau

Đọc `SCIENCE.md`. MVP đã tập trung mono, mô phỏng offline, DSP và benchmark. Những mục chưa triển khai gồm đa microphone/beamforming/DOA, AI/PyTorch, LMS/NLMS/RLS với reference phù hợp, Reassigned STFT, STOI/PESQ, full automatic ridge fitting, đa ngôn ngữ, lịch sử dự án, báo cáo PDF/MAT/NPZ/XLSX. Nên ưu tiên thu dữ liệu noise-only, xác thực tham số chirp/PSD và tách test độc lập trước khi xây dựng các module này. Để mở rộng sang nghiên cứu nặng, có thể tách DSP sang Web Worker hoặc Python/FastAPI (không nằm trong bản này).

## 9. Tài liệu tham khảo triển khai

- Capacitor v8 environment: https://capacitorjs.com/docs/v8/getting-started/environment-setup
- Install Capacitor: https://capacitorjs.com/docs/getting-started
- Workflow: https://capacitorjs.com/docs/v8/basics/workflow
- Native file export: https://capacitorjs.com/docs/v8/apis/filesystem ; https://capacitorjs.com/docs/v8/apis/share
- Netlify static deploy: https://docs.netlify.com/deploy/create-deploys/
