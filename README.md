# 🎯 Advanced Interactive Graph Visualization Application

Ứng dụng trực quan hóa đồ thị tương tác đầy đủ tính năng, hỗ trợ nhiều loại biểu đồ và các kỹ thuật tương tác nâng cao.

![Dashboard](https://img.shields.io/badge/Dash-3.0+-blue)
![Plotly](https://img.shields.io/badge/Plotly-5.0+-green)
![Python](https://img.shields.io/badge/Python-3.8+-yellow)

## ✨ Tính Năng Chính

### 📊 Đa Dạng Loại Biểu Đồ
- **Network Graph 2D**: Đồ thị mạng với 4 thuật toán layout (Spring, Circular, Kamada-Kawai, Spectral)
- **Network Graph 3D**: Visualization 3D với khả năng xoay 360°
- **Treemap**: Biểu đồ hình chữ nhật phân cấp
- **Sunburst**: Biểu đồ tròn phân cấp từ tâm ra ngoài

### 🎥 Tương Tác với Camera Ảo
- ✅ **Di chuyển (Pan)**: Kéo thả để di chuyển view
- ✅ **Phóng to/Thu nhỏ (Zoom)**: Scroll hoặc dùng toolbar
- ✅ **Xoay (Rotate)**: Xoay tự do trong chế độ 3D
- ✅ **Reset View**: Quay về trạng thái ban đầu

### 🖱️ Tương Tác với Đồ Thị
- ✅ **Chọn Nodes**: Click để select/deselect, hỗ trợ multi-select
- ✅ **Làm Nổi Bật**: Nodes được chọn highlight màu vàng với kích thước lớn hơn
- ✅ **Ẩn/Hiện**: Hide selected nodes hoặc show all
- ✅ **Xem Chi Tiết**: Panel thông tin chi tiết cho mỗi node
- ✅ **Hover Information**: Tooltip hiển thị thông tin khi di chuột

### 🔍 Focus+Context
- ✅ **Fisheye Lens**: Hiệu ứng "kính lúp" với độ mạnh điều chỉnh được (1-5)
- ✅ **Overview Map**: Mini-map hiển thị toàn cảnh với color coding

### 📏 Ẩn Chọn Lọc
- ✅ **Roll-up**: Thu gọn đồ thị theo hierarchy level (L0-L3)
- ✅ **Drill-down**: Mở rộng chi tiết vùng được chọn với context depth điều chỉnh được

## 🚀 Cài Đặt và Chạy

### Yêu Cầu
- Python 3.8+
- pip hoặc conda

### Cài Đặt Dependencies

```bash
pip install -r requirements.txt
```

Hoặc cài đặt thủ công:

```bash
pip install dash dash-bootstrap-components plotly networkx numpy
```

### Chạy Ứng Dụng

```bash
python app.py
```

Mở trình duyệt tại: **http://localhost:8050**

## 📖 Hướng Dẫn Sử Dụng Nhanh

### 1. Chọn Loại Đồ Thị
- Dropdown **"Graph Type"**: Chọn Hierarchical Tree hoặc Random Network
- Click **"Regenerate Graph"** để tạo đồ thị mới

### 2. Chọn Visualization
- Dropdown **"Visualization Type"**: Chọn 2D Network, 3D Network, Treemap, hoặc Sunburst
- Với Network: Chọn Layout Algorithm

### 3. Tương Tác Cơ Bản
- **Click** vào node để chọn
- **Scroll** để zoom in/out
- **Kéo** để pan (di chuyển view)
- **Hover** để xem thông tin

### 4. Sử Dụng Fisheye
1. Nhập Node ID vào ô "Fisheye Focus Node"
2. Điều chỉnh slider "Fisheye Strength"
3. Quan sát hiệu ứng phóng đại vùng focus

### 5. Roll-up (Thu gọn)
- Di chuyển slider "Hierarchy Level"
- L0: Chỉ root
- L3: Tất cả levels

### 6. Drill-down (Mở rộng)
1. Chọn một hoặc nhiều nodes
2. Điều chỉnh "Context Depth" (1-3)
3. Click "Drill-Down Selected"
4. Click "Reset All" để quay lại

### 7. Ẩn/Hiện Nodes
1. Chọn nodes muốn ẩn
2. Click "Hide Selected"
3. Click "Show All" để hiện lại tất cả

## 📂 Cấu Trúc Project

```
/workspace/
├── app.py                      # Main application
├── utils/
│   ├── graph_processor.py      # Fisheye, focus-context, drill-down, roll-up
│   ├── data_manager.py         # Graph data management
│   └── converter_graph.py      # Graph to visualization converters
├── requirements.txt            # Dependencies
├── README.md                   # Tài liệu này
└── GUIDE.md                    # Hướng dẫn chi tiết
```

## 🎮 Các Tính Năng Nâng Cao

### Fisheye Lens
- Dựa trên mô hình Furnas (1986)
- Công thức: `factor = (d+1)*r / (d*r + 1)`
- Phóng đại vùng focus, thu nhỏ vùng xa

### Focus+Context
- Phân loại nodes: Focus, Context, Hidden
- Context depth điều chỉnh được
- Giảm information overload

### 3D Visualization
- Layout 3D với Spring algorithm
- Camera xoay tự do
- Ánh sáng và shading tự động

## 📊 Demo Workflows

### Workflow 1: Khám Phá Đồ Thị Lớn
```
1. Roll-up → L1
2. Chọn vùng quan tâm
3. Drill-down (depth=2)
4. Fisheye để xem chi tiết
5. Hide nodes không cần thiết
```

### Workflow 2: Phân Tích Hierarchy
```
1. Bắt đầu với Sunburst
2. Click để zoom vào branches
3. Chuyển sang Network 2D
4. Dùng Circular layout
5. Roll-up từng level để phân tích
```

### Workflow 3: Presentation
```
1. Chuyển sang 3D Network
2. Xoay để show perspective
3. Select key nodes (highlight)
4. Drill-down vào phần quan trọng
5. Fisheye để focus attention
```

## 🎨 Screenshots

### Network 2D với Fisheye
- Hiệu ứng "kính lúp" phóng đại vùng focus
- Nodes được chọn highlight vàng

### Network 3D
- Xoay 360° để quan sát từ mọi góc
- Depth perception với 3D space

### Treemap & Sunburst
- Hierarchical visualization
- Size proportional to weight
- Interactive zoom

## 🔧 Technical Details

### Technologies
- **Dash**: Reactive web framework
- **Plotly**: Interactive charts
- **NetworkX**: Graph algorithms & structures
- **Bootstrap**: Responsive UI
- **NumPy**: Numerical operations

### Graph Algorithms
- **Spring Layout**: Force-directed (Fruchterman-Reingold)
- **Kamada-Kawai**: Energy minimization
- **Spectral**: Eigenvalue-based
- **Circular**: Ring arrangement

### Performance
- Optimized for graphs with < 100 nodes
- Automatic tree conversion for Treemap/Sunburst
- Lazy rendering with caching

## 📚 Tài Liệu Tham Khảo

- Furnas, G. W. (1986). Generalized fisheye views. ACM CHI
- Card, S. K., Mackinlay, J. D., & Shneiderman, B. (1999). Readings in information visualization
- Fruchterman, T. M., & Reingold, E. M. (1991). Graph drawing by force-directed placement
- Ware, C. (2012). Information visualization: perception for design

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

MIT License - feel free to use for any purpose

## 👨‍💻 Author

Advanced Graph Visualization System

## 📞 Support

- 📖 **Chi tiết**: Xem `GUIDE.md`
- 🐛 **Issues**: Report bugs via GitHub Issues
- 💡 **Ideas**: Feature requests welcome

---

**Happy Graph Exploring! 🎉📊🔍**
