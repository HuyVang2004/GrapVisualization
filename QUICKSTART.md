# ⚡ Quick Start Guide

Hướng dẫn nhanh để chạy ứng dụng trong 5 phút!

## 🚀 Chạy Ngay

### Cách 1: Script Tự Động (Khuyến Nghị)

```bash
./run_app.sh
```

Script sẽ tự động:
1. ✓ Check dependencies
2. ✓ Install packages
3. ✓ Run tests
4. ✓ Start app

### Cách 2: Thủ Công

```bash
# Bước 1: Cài đặt
pip install -r requirements.txt

# Bước 2: Chạy
python app.py

# Bước 3: Mở trình duyệt
# → http://localhost:8050
```

## 🎯 5 Thao Tác Đầu Tiên

### 1️⃣ Chọn Visualization (5 giây)
- Click dropdown **"Visualization Type"**
- Chọn: `🔮 3D Network Graph`
- ➜ Thấy đồ thị 3D xoay được

### 2️⃣ Chọn Node (10 giây)
- Click vào bất kỳ node nào
- ➜ Node chuyển màu vàng (selected)
- ➜ Panel bên phải hiện thông tin chi tiết

### 3️⃣ Thử Fisheye (20 giây)
- Chuyển về **"2D Network Graph"**
- Nhập `0` vào ô **"Fisheye Focus Node"**
- Di chuyển slider **"Fisheye Strength"** → 5
- ➜ Thấy hiệu ứng "kính lúp"

### 4️⃣ Roll-up (15 giây)
- Di chuyển slider **"Hierarchy Level"** từ L3 → L0
- ➜ Thấy nodes dần biến mất (chỉ còn root)
- Di chuyển ngược lại L0 → L3
- ➜ Thấy nodes dần hiện ra

### 5️⃣ Drill-down (30 giây)
- Reset về L3 (full graph)
- Click chọn 2-3 nodes
- Click nút **"🔎 Drill-Down Selected"**
- ➜ Chỉ còn vùng xung quanh nodes đã chọn
- Click **"🔄 Reset All"** để quay lại

## 🎮 Thao Tác Cơ Bản

| Hành động | Cách thực hiện |
|-----------|----------------|
| **Zoom In** | Scroll lên hoặc nút `+` |
| **Zoom Out** | Scroll xuống hoặc nút `-` |
| **Pan (Di chuyển)** | Kéo chuột |
| **Chọn Node** | Click vào node |
| **Xem thông tin** | Click hoặc hover |
| **Xoay (3D)** | Kéo chuột trong 3D mode |

## 📊 Thử 4 Loại Visualization

### Network 2D
```
Viz Type: 2D Network Graph
Layout: Spring (Force-directed)
→ Đồ thị mạng truyền thống
```

### Network 3D
```
Viz Type: 3D Network Graph
→ Xoay để xem từ mọi góc
```

### Treemap
```
Viz Type: Treemap
→ Hình chữ nhật phân cấp
```

### Sunburst
```
Viz Type: Sunburst
→ Hình tròn từ tâm ra ngoài
```

## 🔍 Thử Các Tính Năng Nâng Cao

### Fisheye Lens
1. Chuyển về 2D Network
2. Input node ID: `0`
3. Strength: `3-5`
4. ➜ Quan sát hiệu ứng phóng đại

### Hide Nodes
1. Chọn vài nodes
2. Click **"Hide Selected"**
3. Click **"Show All"** để hiện lại

### Context Depth
1. Chọn 1 node
2. Điều chỉnh **"Context Depth"**: 1→2→3
3. Click **"Drill-Down"**
4. ➜ Thấy vùng mở rộng dần

## 🎨 Thử Layout Algorithms

### Spring (Mặc định)
```
Layout: Spring
→ Tự nhiên, organic
```

### Circular
```
Layout: Circular
→ Nodes sắp vòng tròn
```

### Kamada-Kawai
```
Layout: Kamada-Kawai
→ Tối ưu khoảng cách
```

### Spectral
```
Layout: Spectral
→ Dựa trên eigenvalues
```

## 🗺️ Sử Dụng Overview Map

- Vị trí: Panel phải, góc trên
- **Màu vàng**: Nodes đang chọn
- **Màu xanh**: Nodes đang hiện
- **Màu xám**: Nodes bị ẩn
- ➜ Giúp định hướng trong graph lớn

## 📖 Workflows Gợi Ý

### Workflow A: Khám Phá Nhanh (2 phút)
1. 3D Network → Xoay xem
2. Chọn nodes → Xem details
3. Hide một vài nodes
4. Treemap → Xem hierarchy

### Workflow B: Phân Tích Sâu (5 phút)
1. 2D Network, Spring layout
2. Roll-up → L1 (giảm complexity)
3. Chọn vùng quan tâm
4. Drill-down depth=2
5. Fisheye focus vào node chính
6. Pan/zoom để explore

### Workflow C: Demo Đẹp (3 phút)
1. 3D Network
2. Xoay một vòng
3. Chọn key nodes (highlight vàng)
4. Sunburst → Click zoom
5. Treemap → Show size
6. Quay lại 2D + Circular layout

## ⚙️ Customize

### Tạo Graph Mới
```
1. Graph Type: Hierarchical / Network
2. Click "Regenerate Graph"
→ Graph mới random
```

### Reset Mọi Thứ
```
Click "Reset All"
→ Về trạng thái ban đầu
```

## 🆘 Troubleshooting

### App không mở
```bash
# Check port
lsof -i :8050

# Thử port khác
# Sửa trong app.py: app.run(port=8051)
```

### Import error
```bash
pip install --upgrade -r requirements.txt
```

### Graph trống
```
Click "Regenerate Graph"
```

### 3D lag
```
1. Chuyển về 2D
2. Hoặc Roll-up để giảm nodes
```

## 📚 Tài Liệu Đầy Đủ

- **Chi tiết**: `GUIDE.md`
- **Features**: `FEATURES.md`  
- **Overview**: `README.md`
- **Summary**: `SUMMARY.md`

## 🎓 Tips & Tricks

💡 **Tip 1**: Dùng Overview Map để navigate graph lớn  
💡 **Tip 2**: Fisheye strength 2-3 là optimal  
💡 **Tip 3**: Drill-down trước khi Fisheye để focus tốt hơn  
💡 **Tip 4**: 3D đẹp nhưng 2D dễ analyze hơn  
💡 **Tip 5**: Circular layout tốt cho symmetric graphs  

## ✨ Fun Things to Try

1. 🎯 3D + Xoay liên tục
2. 🔍 Fisheye strength 5 + di chuyển focus node
3. 🌊 Roll-up từ L3→L0→L3 (xem animation)
4. 🎨 So sánh 4 layouts với cùng 1 graph
5. 🎪 Hide random nodes → Show all (surprise effect)

---

**Enjoy exploring! 🎉**

Câu hỏi? Đọc `GUIDE.md` hoặc check `FEATURES.md`
