# 🎯 Advanced Graph Visualization System - Hướng Dẫn Sử Dụng

## 📋 Tổng Quan

Ứng dụng trực quan hóa đồ thị tương tác với đầy đủ các tính năng:
- ✅ Vẽ nhiều loại đồ thị: Network (2D/3D), Tree, Treemap, Sunburst
- ✅ Tương tác với camera ảo: di chuyển, phóng to, thu nhỏ, xoay (3D)
- ✅ Tương tác với đồ thị: chọn, làm nổi bật, ẩn, xem chi tiết
- ✅ Focus+Context: Fisheye lens
- ✅ Ẩn chọn lọc: Roll-up và Drill-down

## 🚀 Cài Đặt và Chạy

```bash
# Cài đặt dependencies
pip install dash dash-bootstrap-components plotly networkx numpy

# Chạy ứng dụng
python app.py

# Mở trình duyệt tại: http://localhost:8050
```

## 🎮 Các Tính Năng Chi Tiết

### 1. 📊 Vẽ Đồ Thị Đa Dạng

#### **Network Graph (2D)**
- Hiển thị đồ thị dạng mạng với các nodes và edges
- Hỗ trợ nhiều thuật toán layout:
  - 🌀 **Spring (Force-directed)**: Layout tự nhiên dựa trên lực hút/đẩy
  - ⭕ **Circular**: Sắp xếp nodes theo hình tròn
  - 🎯 **Kamada-Kawai**: Layout tối ưu khoảng cách
  - 🌈 **Spectral**: Layout dựa trên phân tích phổ

#### **Network Graph (3D)**
- Visualize đồ thị trong không gian 3D
- **Xoay tự do** bằng chuột để quan sát từ mọi góc độ
- Zoom và pan trong không gian 3D

#### **Treemap**
- Hiển thị cấu trúc phân cấp dạng hình chữ nhật lồng nhau
- Kích thước tỷ lệ theo trọng số (weight)
- Màu sắc theo giá trị

#### **Sunburst**
- Hiển thị phân cấp dạng hình tròn từ trong ra ngoài
- Mỗi level là một vòng tròn
- Click để zoom vào từng phần

### 2. 🎥 Tương Tác với Camera Ảo

#### **Di chuyển (Pan)**
- Kéo thả trên đồ thị để di chuyển view
- Hoặc dùng nút Pan trong toolbar

#### **Phóng to / Thu nhỏ (Zoom)**
- **Scroll chuột** để zoom in/out
- Dùng nút Zoom In/Out trong toolbar
- Box select để zoom vào vùng cụ thể

#### **Xoay (Rotate) - Chỉ 3D**
- Kéo chuột để xoay đồ thị 3D
- Quan sát từ mọi góc độ
- Shift + kéo để pan

#### **Reset View**
- Nút "Reset Scale" trên toolbar
- Hoặc nút "🔄 Reset All" để reset toàn bộ

### 3. 🖱️ Tương Tác với Các Phần của Đồ Thị

#### **Chọn Nodes**
- **Click vào node** để chọn/bỏ chọn
- Nodes được chọn sẽ **highlight màu vàng (gold)**
- Kích thước node tăng lên khi được chọn
- Hỗ trợ **multi-select** (chọn nhiều nodes)

#### **Làm Nổi Bật (Highlight)**
- Nodes được chọn tự động highlight
- Hiển thị danh sách nodes đã chọn ở panel bên phải
- Overview map cũng highlight nodes đã chọn

#### **Ẩn Nodes**
- Chọn nodes muốn ẩn
- Click nút **"👁️ Hide Selected"**
- Nodes sẽ biến mất khỏi đồ thị chính
- Click **"👁️‍🗨️ Show All"** để hiện lại tất cả

#### **Xem Chi Tiết**
- Click vào node để xem thông tin chi tiết
- Panel "Node Details" hiển thị:
  - Node ID và Label
  - Description
  - Category
  - Weight (trọng số)
  - Level (mức độ phân cấp)
  - Degree (số node kề)
  - Danh sách các neighbors

#### **Hover Information**
- Di chuột qua node để xem tooltip với thông tin tóm tắt
- Di chuột qua edge để xem thông tin kết nối

### 4. 🔍 Focus+Context: Fisheye Lens

Fisheye lens tạo hiệu ứng "kính lúp" - phóng đại vùng focus và thu nhỏ vùng xung quanh.

#### **Cách Sử Dụng:**
1. Nhập **Node ID** vào ô "Fisheye Focus Node"
2. Điều chỉnh **Fisheye Strength** (1-5):
   - 1: Hiệu ứng yếu
   - 5: Hiệu ứng mạnh
3. Node focus sẽ được phóng to, các nodes xung quanh bị méo dạng

#### **Ứng Dụng:**
- Xem chi tiết một vùng mà vẫn giữ context
- Phù hợp với đồ thị lớn, phức tạp
- Kết hợp với pan/zoom để điều hướng hiệu quả

### 5. 📏 Ẩn Chọn Lọc: Roll-up và Drill-down

#### **Roll-up (Thu gọn)**
Thu gọn đồ thị bằng cách chỉ hiển thị các nodes đến một mức độ (level) nhất định.

**Cách Sử Dụng:**
1. Điều chỉnh slider **"Hierarchy Level"** (L0 - L3)
2. Chỉ các nodes ở level ≤ giá trị slider sẽ hiển thị
3. Ví dụ:
   - L0: Chỉ hiển thị root
   - L1: Root + con trực tiếp
   - L2: Root + 2 tầng đầu
   - L3: Hiển thị tất cả

**Ứng Dụng:**
- Xem tổng quan đồ thị phân cấp
- Tránh bị overwhelm bởi quá nhiều nodes
- Duyệt từng tầng một

#### **Drill-down (Mở rộng chi tiết)**
Zoom vào một vùng cụ thể của đồ thị, chỉ hiển thị nodes được chọn và neighbors.

**Cách Sử Dụng:**
1. **Chọn một hoặc nhiều nodes** (click để select)
2. Điều chỉnh **"Context Depth"** (1-3):
   - 1: Chỉ hiển thị selected nodes + neighbors trực tiếp
   - 2: + neighbors của neighbors
   - 3: + thêm một tầng nữa
3. Click nút **"🔎 Drill-Down Selected"**
4. Đồ thị sẽ chỉ hiển thị vùng được chọn
5. Click **"🔄 Reset All"** để quay lại đồ thị đầy đủ

**Ứng Dụng:**
- Phân tích chi tiết một phần của đồ thị lớn
- Giảm độ phức tạp hiển thị
- Focus vào vùng quan tâm

### 6. 🗺️ Overview Map (Context View)

Panel "Overview Map" ở góc phải trên cung cấp:
- **Toàn cảnh** của đồ thị gốc
- **Color coding**:
  - 🟡 Vàng: Nodes được chọn
  - 🔵 Xanh: Nodes đang hiển thị
  - ⚪ Xám: Nodes bị ẩn
- Giúp định hướng khi zoom/pan vào đồ thị lớn

### 7. 📊 Graph Controls

#### **Graph Type**
- 🌳 **Hierarchical Tree**: Đồ thị cây cân bằng (balanced tree)
- 🕸️ **Random Network**: Đồ thị mạng ngẫu nhiên

#### **Regenerate Graph**
- Tạo đồ thị mới ngẫu nhiên
- Giữ nguyên loại đã chọn

#### **Reset All**
- Reset tất cả selections, hidden nodes
- Quay về đồ thị gốc đầy đủ
- Clear fisheye và drill-down

## 💡 Workflow Gợi Ý

### Scenario 1: Khám Phá Đồ Thị Lớn
1. Bắt đầu với **Roll-up** ở level thấp (L0 hoặc L1)
2. Sử dụng **Overview Map** để định hướng
3. Chọn vùng quan tâm và **Drill-down**
4. Dùng **Fisheye** để xem chi tiết mà vẫn giữ context
5. **Hide** các nodes không quan trọng
6. Pan/Zoom để điều chỉnh view

### Scenario 2: Phân Tích Cấu Trúc Phân Cấp
1. Chọn visualization **Sunburst** hoặc **Treemap**
2. Click vào các phần để zoom
3. Quan sát phân bổ weight/size
4. Chuyển sang **Network 2D** để xem relationships
5. Dùng **Circular layout** để thấy rõ cấu trúc

### Scenario 3: Present/Demo
1. Sử dụng **Network 3D** để ấn tượng
2. Xoay từ từ để show các góc nhìn
3. Chọn nodes quan trọng để highlight
4. Drill-down vào phần cần present
5. Dùng Fisheye để focus attention

## 🎨 Customization

### Màu Sắc
- Nodes được tô màu theo **level** trong hierarchy
- Palette mặc định: Đỏ, Xanh dương, Xanh lá, Cam, Tím
- Selected nodes: Vàng (Gold)
- Hidden nodes (trong overview): Xám

### Kích Thước
- Node size tỷ lệ nghịch với level (càng sâu càng nhỏ)
- Selected nodes to hơn 1.8x
- Edge width: 1.5px (2D), 2px (3D)

## 🐛 Troubleshooting

**Đồ thị không hiển thị:**
- Kiểm tra có nodes trong đồ thị không
- Thử click "Regenerate Graph"
- Kiểm tra không có quá nhiều nodes bị hidden

**Drill-down không hoạt động:**
- Đảm bảo đã chọn ít nhất 1 node
- Kiểm tra graph type có phù hợp không

**3D Graph lag:**
- Giảm số nodes (dùng Roll-up hoặc Drill-down)
- Chuyển về 2D nếu máy yếu

**Fisheye không thấy hiệu ứng:**
- Kiểm tra Node ID nhập vào có tồn tại không
- Tăng Fisheye Strength
- Đảm bảo đang ở chế độ 2D Network

## 📚 Tài Liệu Tham Khảo

- **Fisheye Views**: Furnas, G. W. (1986). Generalized fisheye views
- **Force-directed Layout**: Fruchterman & Reingold (1991)
- **Focus+Context**: Card, Mackinlay & Shneiderman (1999)
- **Information Visualization**: Ware, C. (2012)

## 🔧 Technical Stack

- **Dash**: Web framework
- **Plotly**: Visualization library
- **NetworkX**: Graph algorithms
- **Bootstrap**: UI components
- **NumPy**: Numerical computations

## 📝 Notes

- Ứng dụng chỉ hoạt động với đồ thị có cấu trúc cây (tree) cho Treemap/Sunburst
- Nếu đồ thị không phải tree, sẽ tự động convert sang minimum spanning tree
- 3D visualization có thể chậm với đồ thị > 100 nodes

---

**Chúc bạn khám phá đồ thị vui vẻ! 🎉**
