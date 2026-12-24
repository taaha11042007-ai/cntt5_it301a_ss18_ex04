
import re

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    return [
        ["VJ1001", "Thường", "12C"],
        ["VJ1002", "SkyBoss", "2A"],
        ["VJ1003", "Thường", "31F"],
        ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
        ["VJ1005", "Thường", "31A"],
        ["VJ1006", "SkyBoss", "1C"]
    ]


def parse_seat(text):
    seat = str(text).strip().upper()

    if re.fullmatch(r"(?:[1-9]|[1-3][0-9]|40)[A-F]", seat) is None:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    return int(seat[:-1]), seat[-1]


def group_rank(name):
    normalized = str(name).strip().casefold()

    for index, group in enumerate(GROUPS):
        if normalized == group.casefold():
            return index

    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    normalized_ticket = str(ticket).strip().upper()

    if re.fullmatch(r"VJ[0-9]{4}", normalized_ticket) is None:
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    normalized_group = GROUPS[group_rank(group)]

    row, letter = parse_seat(seat)
    normalized_seat = f"{row}{letter}"

    for passenger in passengers:
        if passenger[0].upper() == normalized_ticket:
            raise ValueError(f"Hành khách đã check-in: {normalized_ticket}")

    for passenger in passengers:
        if passenger[2].upper() == normalized_seat:
            raise ValueError(f"Ghế {normalized_seat} đã có người")

    passengers.append([
        normalized_ticket,
        normalized_group,
        normalized_seat
    ])

    return normalized_ticket


def boarding_order(passengers):
    ordered = [passenger[:] for passenger in passengers]

    for index in range(1, len(ordered)):
        current = ordered[index]

        row, letter = parse_seat(current[2])
        current_key = (group_rank(current[1]), -row, letter)

        position = index - 1

        while position >= 0:
            previous = ordered[position]

            previous_row, previous_letter = parse_seat(previous[2])
            previous_key = (
                group_rank(previous[1]),
                -previous_row,
                previous_letter
            )

            if previous_key <= current_key:
                break

            ordered[position + 1] = ordered[position]
            position -= 1

        ordered[position + 1] = current

    return ordered


def board(passengers, k_text):
    maximum = len(passengers)
    value = str(k_text).strip()

    if re.fullmatch(r"[0-9]+", value) is None:
        raise ValueError(f"Số khách phải từ 1 đến {maximum}")

    count = int(value)

    if count < 1 or count > maximum:
        raise ValueError(f"Số khách phải từ 1 đến {maximum}")

    ordered = boarding_order(passengers)
    invited = ordered[:count]
    invited_tickets = [passenger[0] for passenger in invited]
    invited_set = set(invited_tickets)

    passengers[:] = [
        passenger for passenger in passengers
        if passenger[0] not in invited_set
    ]

    return invited_tickets
