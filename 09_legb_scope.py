# AI-generated practice example
branch = "West Gate"  # Global


def open_room():
    room = "Reading room"  # Enclosing

    def show_seats():
        seats = [12, 14, 17]  # Local
        print(branch, room, len(seats))  # len is built in

    show_seats()


open_room()
