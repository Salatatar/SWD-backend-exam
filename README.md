# API Usage Examples

## 📚 School

- `GET /api/v1/schools/?name=วิทยา`  
  → รายการโรงเรียนที่มีชื่อประกอบด้วยคำว่า **“วิทยา”**

- `GET /api/v1/schools/1/`  
  → รายละเอียดโรงเรียน พร้อมข้อมูลนับจำนวน  
  - ห้องเรียน (classroom count)  
  - ครู (teacher count)  
  - นักเรียน (student count)  


## 🏫 Classroom

- `GET /api/v1/classrooms/?school=1`  
  → รายการห้องเรียนทั้งหมดของโรงเรียน **id=1**

- `GET /api/v1/classrooms/5/`  
  → รายละเอียดห้องเรียน พร้อมข้อมูล:  
  - รายชื่อครูในห้อง  
  - รายชื่อนักเรียนในห้อง  


## 👨‍🏫 Teacher

- `GET /api/v1/teachers/?school=1`  
  → ครูที่สอนอยู่ในโรงเรียน **id=1**

- `GET /api/v1/teachers/?classroom=5`  
  → ครูที่สอนอยู่ในห้องเรียน **id=5**

- `GET /api/v1/teachers/?firstname=som`  
  → ครูที่มีชื่อประกอบด้วย **“som”**

- `GET /api/v1/teachers/?lastname=chai`  
  → ครูที่มีนามสกุลประกอบด้วย **“chai”**

- `GET /api/v1/teachers/?gender=F`  
  → ครูที่เป็นเพศ **หญิง**


## 👩‍🎓 Student

- `GET /api/v1/students/?school=1`  
  → นักเรียนที่อยู่ในโรงเรียน **id=1**

- `GET /api/v1/students/?classroom=5`  
  → นักเรียนที่อยู่ในห้องเรียน **id=5**

- `GET /api/v1/students/?firstname=an`  
  → นักเรียนที่มีชื่อประกอบด้วย **“an”**

- `GET /api/v1/students/?lastname=chai`  
  → นักเรียนที่มีนามสกุลประกอบด้วย **“chai”**

- `GET /api/v1/students/?gender=M`  
  → นักเรียนที่เป็นเพศ **ชาย**
