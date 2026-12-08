# UAV NoiseLab v1.0.0 — Research prototype

Phòng thí nghiệm mô phỏng nhiễu âm thanh UAV không dừng. Mã nguồn Web/PWA, DSP JavaScript thuần và cấu hình đóng gói Android/iOS bằng Capacitor. Không cần API key, database, backend hoặc microphone; dữ liệu âm thanh được xử lý trên thiết bị.

**Trạng thái:** Repository đã được khởi tạo. Gói mã nguồn `UAV_NoiseLab_GitHub_Ready.zip` cần được nhập đầy đủ trước khi chạy ứng dụng hoặc kích hoạt quy trình GitHub Pages.

## Phạm vi phiên bản 1.0

- Mô phỏng chirp, RPM/BPF, tần số tuyến tính từng đoạn và nhiễu Gaussian có màu.
- Phân tích waveform, FFT, Welch PSD, STFT, ACF và thống kê.
- Khử nhiễu bằng notch, tracking notch, Wiener và spectral subtraction; đánh giá SNR, SI-SDR, RMSE.
- Hiệu chỉnh PSD, sinh dataset, xuất WAV/CSV/JSON/ZIP.
- Web/PWA và cấu hình đóng gói Android/iOS.

## Sau khi nhập mã nguồn

```bash
npm test
npm run build
npm start
```

Mở http://localhost:8000.

GitHub Pages: Settings → Pages → Source → GitHub Actions. Sau khi workflow triển khai thành công, truy cập https://dotrongtuan.github.io/UAV-NoiseLab/.

Đây là prototype nghiên cứu mono; chưa được kiểm chứng với bản ghi UAV thực nghiệm độc lập hay build/test thiết bị Android/iOS.
