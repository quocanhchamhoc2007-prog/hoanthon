student_list = [
{'id':'sv001',
 'name':'Nguyen van a' ,
 'toan_score':8.5,
 'ly_score':7.0,
 'hoa_score':9.0,
 'diemtb':8.17,
 'rank':'giỏi'
 }
]
# hàm tính điểm trung binh 
def avg_score(toan , ly , hoa) :
      return (toan + ly + hoa) / 3
# hàm xếp hạng
def xep_loai(diemtb) :
      if diemtb < 5.0 :
            return 'yếu'
      elif diemtb <7.0 :
            return 'trung bình'
      elif diemtb < 8.0 :
            return 'khá'
      else :
            return 'giỏi'
# hàm nhập điểm 
def nhap_diem(mon_hoc) :
      while True :
            try :
                  socre = float(input(f"nhập điểm môn{mon_hoc}"))
                  if 0 < socre < 10 :
                        return socre
                  else :
                        print("điểm chỉ nằm trong khoảng 0 - 10")
            except :
                  print("lỗi vui lòng nhập lại")
                  
# hàm check trùng sinh viên 
def trung_sinhvien(id) :
      for i in student_list :
            if i['id'] == id :
                  return i
      return None
# hàm hiển thị sinh viên 
def print_student(student_list) :
      if len(student_list) == 0 :
            print("hiện chưa có sinh viên nào")
      else :
            print("______________ Danh sách sinh viên __________________")
            print("+"*100) 
            print(f"{'STT' :<5} | {'Mã sinh viên' :<5} | {'họ tên' :<20} | {'điểm toán' :<5} | {'điểm lý' :<5} | {'điểm hoá' :<5} | {'điểm trung bình' :<5} | {'xếp loại' :<10}")
            for i,v in enumerate(student_list,start=1) :
                  id =v['id']
                  name =v['name']
                  toan = v['toan_score']
                  ly = v['ly_score']
                  hoa = v['hoa_score']
                  dtb = v['diemtb']
                  xep_loai = v['rank']
                  print(f"{i :<5}  {id :<5}  {name :<20} {toan :<5} {ly :<5} {hoa :<5} {dtb :<5} {xep_loai :<10}")
            print("+"*100)

# hàm thêm sinh viên 
def add_student(student_list) :
      while True :
            id = input("nhập mã sinh viên").strip().lower()
            if id == "" :
                  print("mã sinh viên không được để trống")
                  continue
            if trung_sinhvien(id) :
                  print("đã tồn tại sinh viên này rồi")
                  continue 
            break
      while True :
            name = input("nhập họ tên").strip().title()
            if name == "" :
                  print("họ tên không dược dể trống")
                  continue
            else :
                  break
      toan = nhap_diem("Môn toán")
      ly = nhap_diem("môn lý")
      hoa = nhap_diem("môn hoá")
      diemtb = avg_score(toan,ly,hoa)
      hoc_luc = xep_loai(diemtb) 
      new_student = {
            'id':id,
            'name':name,
            'toan_score':toan,
            'ly_score':ly,
            'hoa_score':hoa,
            'diemtb':diemtb,
            'rank':hoc_luc
            
      }
      student_list.append(new_student) 
      print("đã thêm thành công sinh viên")
# hàm cập nhật
def update_student(student_list) :
      while True :
            id = input("nhập mã sinh viên cần cập nhật").strip().lower()
            if id == "" :
                  print("mã sinh viên đang bị rỗng")
                  continue
            sv = trung_sinhvien(id) 
            if sv is None :
                  print("không tìm thấy sinh viên")
                  return
            sv['toan_score'] = nhap_diem("toan")
            sv['ly_score'] = nhap_diem("ly")
            sv['hoa_score'] = nhap_diem("hoa")
            sv['diemtb'] = avg_score(sv['toan_score'],sv['ly_score'],sv['hoa_score'])
            sv['rank'] = xep_loai(sv['diemtb']) 
            print("cập nhật điểm của sinh viên thành công")
# hàm xoá sinh viên 
def remove_student(student_list) :
      while True :
            id = input("nhập mã sinh viên  cần xoá").strip().lower()
            if id == "" :
                  print("mã sinh viên đang bị rỗng") 
                  continue
            sv = trung_sinhvien(id)
            if sv is None :
                  print("không tìm thấy sinh viên cần xoá")
                  return
            comfim_input = input("bạn có chắc chắn muốn xoá sinh vien này k (y/n)").lower()
            if comfim_input == "y" :
                  student_list.remove(sv) 
                  print("đã xoá sinh viên thành công")
            else :
                  print("đã huỷ xoá")

#  hàm tìm kiếm sinh viên 
def shear_student(student_list) :
      ket_qua = []
      lua_chon = input(
            '''
            1. tìm kiếm theo mã sinh viên
            2 . tìm kiếm theo tên
            '''
      )
      match lua_chon :
            case "1" :
                        id = input("nhập mã sinh viên cần tìm kiếm").strip().lower()
                        sv = trung_sinhvien(id)
                        if sv : 
                              ket_qua.append(sv) 
                        else :
                              print("không tìm thấy sinh viên")
                              
            case "2" :
                  name = input("nhập tên cần tìm kiếm").strip().lower()
                  for sv in student_list :
                        if name in sv['name'].lower() :
                              ket_qua.append(sv)
                  if len(ket_qua) == 0 :
                        print("không tìm thấy sinh viên")
      print("kết quả tìm kiếm")
      print(f"{'Ma SV':<10}{'Ho Ten':<25}{'DTB':<10}{'Hoc Luc':<15}")

      for sv in ket_qua:
        print(f"{sv['id']:<10}{sv['name']:<25}{sv['diemtb']:<10}{sv['rank']:<15}")
def thong_ke_diem(student_list) :
    count_gioi = 0 
    count_kha = 0
    count_tb = 0
    count_yeu = 0 
    for i in student_list :
            diemtb = (i['toan_score'] + i['ly_score'] +i['hoa_score']) / 3
            if diemtb >= 8.0 :
                count_gioi += 1
            elif diemtb  >=7.0 :
                count_kha +=1 
            elif diemtb >= 5.0 :
                count_tb += 1
            else :
                count_yeu += 1
    print("tổng sinh viên giỏi là",count_gioi)
    print("tông sinh vien khá là",count_kha)
    print("tổng sinh viên trung bình",count_tb)
    print("tổng sinh viên yếu",count_yeu)
#   hàm sắp sếp
def sort_student(student_list) :
      chon = input('''
1. sắp sếp theo điểm trung bình
2. sắp sếp theo tên
''')
      match chon :
            case "1" :
                  student_list.sort(key=lambda sv:sv['diemtb'],reverse= True) 
            case "2" :
                  student_list.sort(key = lambda sv :sv['name'], reverse = True)
            case _ :
                  print("chỉ chon 1,2")
def main () :
    while True :
            choice = input('''
1 Hiển thị danh sách sinh viên
2 Tiếp nhận sinh viên
3 Cập nhật kết quả học tập
4 Xoá sinh viên
5 Tìm kiếm sinh viên
6 Thống kê điểm TB
7 sắp xếp theo điểm số hoặc tên 
8 thoát
''')
            match choice :
                  case "1" :
                        print_student(student_list)
                  case "2" :
                        add_student(student_list)
                  case "3" :
                        update_student(student_list)
                  case "4" :
                        remove_student(student_list)
                  case "5" :
                        shear_student(student_list)
                  case "6" :
                        thong_ke_diem(student_list) 
                  case "7" :
                        sort_student(student_list)
                  case "8" :
                        print("thoát chương trình")
                        break
                  case _ :
                        print("chỉ chọn ttuwf 1-9")

main()