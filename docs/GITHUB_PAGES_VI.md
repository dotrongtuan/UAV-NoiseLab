# Triển khai UAV NoiseLab lên GitHub Pages

Repository: https://github.com/dotrongtuan/UAV-NoiseLab
Web dự kiến: https://dotrongtuan.github.io/UAV-NoiseLab/

## Phương án không cần workflow

1. Mở https://github.com/dotrongtuan/UAV-NoiseLab/settings/pages
2. Chọn Source = Deploy from a branch; Branch = main; Folder = / (root); Save.
3. Trang index.html tại root sẽ chuyển tới www/. File .nojekyll ngăn Jekyll xử lý tài nguyên tĩnh.
4. Xem trạng thái tại https://github.com/dotrongtuan/UAV-NoiseLab/actions . Mở Web khi deployment thành công.

## Phương án GitHub Actions

Nếu repository có .github/workflows/pages.yml, chọn Source = GitHub Actions. Chạy workflow Test and deploy UAV NoiseLab trên main. Workflow kiểm thử DSP, kiểm tra build, xuất bản trực tiếp www/.

Tài liệu: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

Không commit dữ liệu âm thanh nghiên cứu riêng tư, token hoặc khóa ký.
