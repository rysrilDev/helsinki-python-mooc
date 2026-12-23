from datetime import datetime

def is_it_valid(pic: str):
    if len(pic) > 11:
        return False

    control_list = "0123456789ABCDEFHJKLMNPRSTUVWXY"
    day = pic[:2]
    month = pic[2:4]
    year = pic[4:6]

    if pic[6] == "+":
        century = "18"
    elif pic[6] == "-":
        century = "19"
    elif pic[6] == "A":
        century = "20"
    else:
        raise ValueError
    year = century+year

    try:
        birth_datetime = datetime(int(year) , int(month), int(day))
    except:
        return False

    control = int(pic[:6] + pic[7:10]) % 31
    if control_list[control] == pic[10]:
        return True
    

# Write your solution here

if __name__ == "__main__":
    is_it_valid("230827-906F")
    is_it_valid("120488+246L")
    is_it_valid("310823A9877")
    is_it_valid("081842-720N")