
**พัฒนา api ที่ใช้สำหรับเก็บข้อมูลโรงเรียนและบุคลากรในโรงเรียน(นักเรียนและครู) โดยใช้ Django rest framework ต้องมีการใช้งาน serializer และ filter ด้วย django_filter**

## ซึ่งสิ่งที่ต้องพัฒนามีดังนี้

### 1. การเก็บข้อมูล

#### โรงเรียน(school)

- ชื่อโรงเรียน
- ตัวย่อชื่อโรงเรียน
- ที่อยู่

#### ห้องเรียน(classroom)

- ชั้นปี
- ทับ

#### ครู(teacher)

- ชื่อ
- นามสกุล
- เพศ

#### นักเรียน(student)

- ชื่อ
- นามสกุล
- เพศ

**โดยครูจะสามารถอยู่ได้หลายห้องเรียน และแต่ละห้องเรียนก็สามารมีครูได้หลายคน  ในส่วนของนักเรียนสามารถอยู่ได้เพียงห้องเรียนเดียวและในแต่ละห้องเรียนสามารถมีนักเรียนได้หลายคน**

### 2. API

#### school api

- create school
- school list
  can filter with
  - name
- school detail
  in detail want to know
  - count of classroom
  - count of teacher
  - count of student
- update school
- delete school

#### classroom api

- create classroom
- classroom list
  can filter with
  - school
- classroom detail
  in detail want to know
  - list of teacher
  - list of student
- update classroom
- delete classroom

#### teacher api

- create teacher
- teacher list
  can filter with
  - school
  - classroom
  - firstname
  - last name
  - gender
- teacher detail
  in detail want to know
  - list of classroom
- update teacher
- delete teacher

#### student api

- create student
- student list
  can filter with
  - school
  - classroom
  - firstname
  - last name
  - gender
- student detail
  in detail want to know
  - classroom
- update student
- delete student


#### ------------------------------------------------------------------ ####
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
