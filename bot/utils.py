def is_last_message_from_other(chat_log, my_name="Nihira"):
    try:
        lines = chat_log.strip().split("\n")
        last_line = lines[-1]

        print("Last line:", last_line)

        return my_name.lower() not in last_line.lower()
    except:
        return False