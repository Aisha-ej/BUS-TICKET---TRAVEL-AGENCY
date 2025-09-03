routes= {
        'Kochi to Trivandrum': {'time': '08:00 AM', 'price': 300},
        'Kozhikode to Kochi': {'time': '01:30 PM', 'price': 450},
        'Trivandrum to Palakkad': {'time': '10:00 AM', 'price': 550},
        'Kochi to Bangalore': {'time': '09:00 PM', 'price': 900},
    }
routes_list = list(routes.keys())

while(True):

    valid_name=True
    while(valid_name):
        valid_name = False
        name = input("Enter your name: ")
        for letter in name:
            if not letter.isalpha():
                print("Invalid name! Name should contain only alphabets.")
                valid_name = True
                break

    valid_age=True
    while(valid_age):
        valid_age=False
        age = int(input("Enter your age: "))
        if age>150:
            print("Age doesn't match")
            valid_age=True

    valid_phone=True
    while(valid_phone):
        valid_phone=False
        phone = input("Enter your phone number: ")
        if not phone.isdigit() or len(phone)!=10:
            print("Invalid mobile number! It should be exactly 10 digits and contain only numbers.")
            valid_phone=True


    print("\nAvailable Routes: ")
    for index, i in enumerate(routes, start=1):
        print(index,"-",i)

    select_route_num = int(input("Select your route number from available routes: ")) - 1
    select_route = routes_list[select_route_num]

    total_seats=40
    booked_seats=[]
    available_seats=total_seats - len(booked_seats)


    num_tickets = int(input("Enter number of tickets to book: "))

    for k in range (num_tickets):
        seat_no = input(f"Enter seat number:{k+1} :")

        while not seat_no.isdigit() or int(seat_no) < 1 or int(seat_no) > total_seats or int(seat_no) in booked_seats:
            print("Invalid seat number! Choose a seat between 1 and 40 that is not already booked.")
            seat_no = input("Enter seat number: ")
        seat_no=int(seat_no)
        booked_seats.append(seat_no)
        booked_seats_str = " , ".join(str(seat) for seat in booked_seats)
        print(f"Booked seats number: {booked_seats_str}")


    category = input("Select category (Student / Senior / General): ")

    selected_route = routes[select_route]
    Ticket_Price  = selected_route['price']
    Total_Amount  = num_tickets * Ticket_Price

    if category == "Student":
        discount = Ticket_Price*0.15
    elif category == 'Senior':
        discount = Ticket_Price*.20
    else:
        discount = 0

    Final_Amount  =Total_Amount-discount

    ticket=f"""---------------BUS TICKET - TRAVEL AGENCY---------------
    Passenger Name : {name}
    Phone Number   : {phone}
    Age            : {age}
    Category       : {category}
    Route          : {select_route}
    Departure Time : {selected_route['time']}
    Seats Booked   : {booked_seats_str}
    
    Ticket Price   : ₹{Ticket_Price}
    Total Amount   : ₹{Total_Amount}
    Discount       : ₹{discount}
    Final Amount   : ₹{Final_Amount}
    ------------------------------------------------
    Thank you for booking with us!
    Have a safe journey, {name}!
    """
    print(ticket)

    filename=f"ticket{name}{phone}.txt" #f=name,phone
    file = open(filename,"w")
    file.write(ticket)

    print(f"Ticket saved to {filename}")