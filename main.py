import logging

logging.basicConfig(
    filename='momo_transactions.log',
    level=logging.INFO,
    format='%(asctime)s-%(levelname)s-%(message)s'
)
total_money =20000000;
def deposit():
    global total_money
    print('--Nạp tiền vào ví--')

    while True:
        try:
            deposit_money = int(input('Nhập số tiền bạn muốn nạp:'))
            if deposit_money < 0 :
                print('Số tiền không được âm')
                logging.error(f' InvalidAmountError: Attempted to process {deposit_money}')
                continue

            else:
                total_money = total_money+deposit_money;
                print(f'Nạp tiền thành công: +{deposit_money}')
                print(f'Số dư hiện tại:{total_money}')
                logging.info(f'Deposit successful: +{deposit_money} VND. Current Balance: {total_money}')
                break
        except ValueError:
            print('Không được nhập chữ.Vui lòng nhập lại')
            logging.error('ValueError: Invalid numeric input for deposit.')

def Tranfer():
    global total_money
    print('=====Chuyển tiền=======')
    try:
        phone_number = input('Nhập số điện thoại người nhận:')
        if len(phone_number) != 10:
            print('Số điện thoại phải là 10 số')

        else:
            phone_number = int(phone_number)
            money_pay = int(input('Bạn hãy nhập số tiền cần chuyển:'))
            if money_pay < 0:
                print('Lỗi.Số tiền giao dịch phải lớn hơn 0.')
                logging.error(f' InvalidAmountError: Attempted to process {money_pay}')

            if total_money < money_pay:
                print('Giao dịch thất bại.Số dư không đủ')
                print(f'Số dư hiện tại :{total_money}')
                logging.error(f'Attempted to transfer {money_pay} VND with balance {total_money} VND')
            
            else:
                if money_pay > 1000000:
                    print(f'Chuyển tiền thành công đến số điên thoại {phone_number}:')
                    total_money = total_money-money_pay
                    print(f'Số tiền đã chuyển :{money_pay}')
                    print(f'Số dư hiện tại:{total_money}')
                    logging.warning(f'High value transaction detected: {money_pay} VND to {phone_number}')
                    logging.info(f'Transfer successful: -10000000 VND to {phone_number}. Current Balance: {total_money}')
                
                else:
                    print(f'Chuyển tiền thành công đến số điên thoại {phone_number}:')
                    total_money = total_money-money_pay
                    print(f'Số tiền đã chuyển :{money_pay}')
                    print(f'Số dư hiện tại:{total_money}')
                    logging.info(f'Transfer successful: -10000000 VND to {phone_number}. Current Balance: {total_money}')

    except ValueError:
        print('Không được nhập chữ trong số tiền và số điện thoại')

def Current_balance():
    global total_money
    print('===== Số dư ví MOMO ====')
    print(f'Số dư hiện tại: {total_money}')
    logging.info(f'Balance checked. Current Balance: {total_money}')
    

while True:
    print('========== VÍ MOMO GIẢ LẬP ==========')
    print('1.Nạp tiền vào ví')
    print('2.Chuyển tiền')
    print('3.Xem số dư hiện tại')
    print('4.Thoát chương trình')
    print('=======================================');

    choice = input('Hãy nhập lựa chọn của bạn:')

    match choice:
        case '1':
            deposit()
        case '2':
            Tranfer()
        case '3':
            Current_balance()
        case '4':
            print('Kết thúc chương trình')
            break;