
from memory.memory import (
    create_memory_table,
    save_message,
    get_chat_history,
    clear_memory
)

create_memory_table()

save_message("user", "Hello", session_id="test")
save_message("assistant", "Hi there", session_id="test")

print("Saved:", get_chat_history(session_id="test"))

clear_memory(session_id="test")

print("After clear:", get_chat_history(session_id="test"))