cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]
check = 0 
while check != "5" : 
    print("="*40)
    print(
"""
SHOPEE CART MANAGEMENT SYSTEM
1. Xem chi tiêt giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dôn sô lượng
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
""")
    print("="*40)
    check = input("Mời bạn chọn chức năng (1-5) : ")
    match check :
        case "1" : 
            if len(cart_items) == 0 :
                print("KHông có đơn hàng nào ")
            else :
                print("=== CHI TIẾT GIỎI HÀNG ===")
                a = 0
                b = 0
                print(f"{'STT' :<4} | {'MÃ SP' :<6} | {'TÊN SẢN PHẨM' :<20} | {'SL' :<4} | {'ĐƠN GIÁ' :<10} | {'THÀNH TIỀN' :<10}")
                print("="*75)
                for i ,j in enumerate(cart_items ,start=1) : 
                    thanhtien = j['number']*j['price']
                    a += j['number']
                    b += thanhtien 
                    print(f"{i :<4} | {j['id'] :<6} | {j['name'] :<20} | {j['number'] :<4} | {j['price'] :<10} | {thanhtien :<10}")
                print("="*75)
                print(f"=> TỔNG SỐ SẢN PHẨM TRONG GIỎ HÀNG : {a}")
                print(f"=> TỔNG TIỀN THANH TOÁN : {b:,}đ")
        case "2" : 
                id = input("Nhập mã sản phẩm : ").strip().upper()
                for i in cart_items : 
                     if id in i['id'] : 
                        them = int(input("Nhập số lượng sản phẩm muốn thêm : "))
                        i['number'] += them 
                        break 
                else : 
                    print("KHÔNG TÌM THẤY MÃ SẢN PHẨM!")
                    ten = input("Nhập tên sản phẩm : ").strip().title()
                    soluong = -1
                    dongia = -1
                    while soluong == -1 or dongia == -1 : 
                        soluong = int(input("Nhập số lượng sản phẩm : "))
                        dongia = int(input("Nhập đơn giá mỗi sản phẩm : "))
                        if soluong == -1 or dongia == -1 :  
                            print("Số lượng hoặc đơn giá không hợp lệ")
                    new = {'id' : id , 'name' : ten , 'number' : soluong , 'price' : dongia}
                    cart_items.append(new)
        case "3" : 
            id = input("Nhập mã sản phẩm : ").strip().upper()
            for i in cart_items : 
                     if id in i['id'] : 
                        them = int(input("Nhập số lượng sản phẩm muốn cập nhật : "))
                        i['number'] = them 
                        break 
            else : 
                print("KHÔNG TÌM THẤY MÃ SẢN PHẨM!")
        case "4" : 
            id = input("Nhập mã sản phẩm : ").strip().upper()
            for i,j in enumerate(cart_items) :
                if j["id"] == id : 
                    c = cart_items.pop(i)
                    print(f"Sản phẩm được xóa ")
                    print(f"{j["id"] }  |  {j["name"]}  |  {j['number']} |  {j['price']}")
                    print("SẢN PHẨM ĐÃ ĐƯỢC XÓA THÀNH CÔNG")
                    break
            else : 
                print("KHÔNG TÌM THẤY SẢN PHẨM ")
        case "5" : 
            print("Kết thúc chương trình")
            break 
        case _:
            print("Lựa chọn không hợp lệ ! Vui lòng nhập lại")