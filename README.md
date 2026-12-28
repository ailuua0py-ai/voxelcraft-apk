# VoxelCraft

Game sandbox khối vuông (voxel) kiểu Minecraft cho điện thoại Android:
thế giới 3D vô hạn, có nút ảo (joystick + phá/đặt khối + bay/nhảy).

- Game: HTML5 + WebGL2 thuần trong `game/index.html` (không cần mạng).
- Vỏ Android: WebView native trong `android/` (không phụ thuộc Gradle).
- Build APK: GitHub Actions (`.github/workflows/build.yml`) dùng `aapt2`, `javac`, `d8`, `apksigner` từ Android SDK; mỗi lần push lên `main` sẽ tự tạo GitHub Release kèm `VoxelCraft.apk`.

## Cài đặt
Tải file `VoxelCraft.apk` từ trang Releases và cài trên điện thoại (cho phép cài từ nguồn không xác định).

## Điều khiển
- Joystick trái: di chuyển
- Kéo màn hình bên phải: xoay góc nhìn
- ⛏ Phá / 🧱 Đặt: tác động lên khối đang nhắm (dấu cộng giữa màn hình)
- ⬆ Nhảy / ⬇ Xuống / ✈ Bay
- Thanh dưới: chọn loại khối
