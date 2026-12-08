# UAV NoiseLab v1.0.0 — Research prototype

Phòng thí nghiệm mô phỏng nhiễu âm thanh UAV không dừng. Mã nguồn Web/PWA, DSP JavaScript thuần và cấu hình đóng gói Android/iOS bằng Capacitor 8. Không cần API key, database, backend hoặc microphone. Dữ liệu âm thanh được xử lý trên thiết bị.

## Khởi động (Windows/macOS/Linux)

1. Cài Node.js 22 LTS hoặc mới hơn.
2. Clone repository hoặc tải ZIP, mở terminal tại thư mục chứa `package.json`.
3. Chạy `npm start` và truy cập http://localhost:8000. Không cần `npm install` để chạy web, vì không có package runtime.
4. Bấm **Chạy mô phỏng**, xem Phân tích tín hiệu, chạy benchmark và xuất ZIP.

Nếu có Python 3, có thể thay Node server bằng `python -m http.server 8000 --directory www`. Không mở `www/index.html` bằng double click vì ES modules và PWA cần HTTP.

## Kiểm thử và CLI

```bash
npm test
npm run build
node scripts/experiment.mjs examples/demo.json experiment.zip
```

CLI tạo WAV đồng bộ, JSON thống kê và CSV cho 5 thuật toán × 2 chế độ. 11 unit tests đã đạt trong bản bàn giao cục bộ. Script kiểm thử giao diện `tests/browser_smoke.py` đi kèm nhưng chưa chạy hết do chính sách Chromium trong môi trường tạo file chặn localhost. Chưa build/test thiết bị Android/iOS.

## Chức năng

| Màn hình | Chức năng đã viết |
|---|---|
| Cấu hình mô phỏng | BPF/RPM, chirp độc lập, tần số không đổi/tuyến tính/từng đoạn/phi tuyến, seed, Gaussian trắng/hồng/nâu/PSD tùy chỉnh, RMS, SNR, upload audio sạch, gợi ý cửa sổ Gaussian |
| Phân tích | Waveform, FFT, Welch PSD, STFT có overlay, ACF đoạn đầu, histogram PDF/CDF, RMS theo thời gian, thống kê, phát âm thanh |
| Khử nhiễu | Baseline, fixed spectral notch, frame-wise tracking notch, Wiener gain, spectral subtraction; practical và oracle; SNR, SI-SDR, MSE/RMSE, ms |
| Hiệu chỉnh | Upload bản ghi noise-only, PSD nền trung vị cục bộ, đỉnh PSD, áp dụng PSD; đối chiếu bản ghi độc lập bằng PSD, LSD, sai số L1 và RMS |
| Dataset | Batch 1–50 mẫu, seed và SNR, WAV clean/noise/mixture, metadata JSON/CSV, ZIP |
| Dự án & export | Lưu cấu hình JSON/localStorage, xuất WAV, CSV, JSON, PNG và ZIP |

Đây là phiên bản nghiên cứu mono, không phải sản phẩm đã được kiểm định. Các giới hạn và kế hoạch mở rộng được nêu trong [docs/DEPLOY_VI.md](docs/DEPLOY_VI.md) và [docs/SCIENCE.md](docs/SCIENCE.md).

## Cấu trúc

```
www/                 Static web build, cũng là mã nguồn giao diện
  index.html         6 màn hình
  style.css          Responsive / dark mode
  app.mjs            Điều phối giao diện, file, audio, export
  dsp.mjs            Bộ máy mô phỏng, FFT/STFT, filter, metrics
  charts.mjs         Đồ thị Canvas
  sw.js              Offline cache
  manifest.webmanifest, icon*  PWA
scripts/             Local server, kiểm tra build, CLI
examples/demo.json   Cấu hình chạy mẫu
tests/              Unit test và smoke test (Python Playwright tùy chọn)
docs/               Tài liệu triển khai, toán học
capacitor.config.json Cấu hình native wrapper (chưa sinh ios/android)
netlify.toml          Cấu hình static hosting
Dockerfile            Nginx static image
```

## GitHub Pages

Web dự kiến: https://dotrongtuan.github.io/UAV-NoiseLab/

Trong Settings → Pages, chọn Deploy from a branch → main → / (root) → Save. Trang index.html ở root chuyển sang www/. Nếu dùng workflow GitHub Actions, chọn Source = GitHub Actions; workflow xuất bản trực tiếp www/. Xem [hướng dẫn](docs/GITHUB_PAGES_VI.md). Chưa xác nhận website công khai hoạt động cho đến khi GitHub báo triển khai thành công.

Hai icon PNG được raster hóa lại từ hình SVG gốc trong quá trình import; mã nguồn DSP và giao diện không thay đổi. Không upload dữ liệu đo riêng tư hoặc bản PDF.
