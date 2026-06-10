products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]

def show_products():
    if len(products) == 0:
        print("Danh sách trống");
        return;

    print("-"*40);
    
    print(
        f"| {'id':<8}"
        f"| {'name':<15}"
        f"| {'price':<10}"
    )
    print("-"*40);

    for san_pham in products:
        print(
            f"| {san_pham["id"]:<8}"
            f"| {san_pham["name"]:<15}"
            f"| {san_pham["price"]:<10}"
        );

    print("-"*40);

def add_product():

    while True:
        id = input("Nhập id: ");
        if id == "":
            print("không được để trống");
            continue;
        break

    while True:
        ten_san_pham = input("Nhập tên sản phẩm: ");
        if ten_san_pham == "":
            print("không được để trống");
            continue
        break
    
    while True:
        try:
            gia_ban = int(input("Nhập giá bán: "));

            if not gia_ban:
                print("không được để trống ");

            if gia_ban == 0:
                print("giá bán phải lớn hơn 0");
                continue
        
            if gia_ban < 0:
                print("giá bán phải là số nguyên dương");
                continue
            break;
        except:
            print("phải nhập số")
            continue
            
        
    san_pham_moi = {
        "id": id,
        "name": ten_san_pham,
        "price": gia_ban,
    }

    products.append(san_pham_moi);
    print("Thêm mới thành công");
    return



def update_price():
    if len(products) == 0:
        print("danh sách đang trống");
        return;

    ma = input("nhập id cần cập nhật: ");
    
    tim_thay = False;
    for san_pham in products:
        tim_thay = True;
        if ma == san_pham["id"]:

            while True:
                id_moi = input("Nhập id: ");
                if id_moi == "":
                    print("không được để trống");
                    continue
                break

            while True:
                ten_san_pham_moi = input("Nhập tên sản phẩm: ");
                if ten_san_pham_moi == "":
                    print("không được để trống");
                    continue
                break
            while True:
                try:
                    gia_ban_moi = int(input("Nhập giá bán: "));

                    if gia_ban_moi == "":
                        print("không được để trống ");

                    if gia_ban_moi == 0:
                        print("giá bán phải lớn hơn 0");
                
                    if gia_ban_moi < 0:
                        print("giá bán phải là số nguyên dương");

                    break;
                except:
                    print("phải nhập số")
                    continue

    if tim_thay == False:
        print("không tìm thấy sản phẩm có mã id");
        return;

    san_pham["id"] = id_moi
    san_pham["name"] = ten_san_pham_moi
    san_pham["price"] = gia_ban_moi

    print("cập nhật thành công")
    return
        

while True:
    menu_title = f"QUẢN LÝ CỬA HÀNG - MINI STORE".center(50,"=");
    choice = input(f"""
1. xem danh sách sản phẩm hiện có
2. thêm mới một sản phẩm
3. cập nhật giá sản phẩm theo id
4. thoát chương trình
{len(menu_title)*"="}
chọn chương trình từ (1 - 4): """);

    match choice:
        case "1":
            show_products();
        case "2":
            add_product();
        case "3":
            update_price();
        case "4":
            print("thoát chương trình thành công");
            break;
        case _:
            print("nhập sai vui lòng nhập lại");
        


