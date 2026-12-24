
from memory.memory import (
    create_memory_table,
    save_message,
    get_chat_history
)

create_memory_table()

save_message("user", "What is RAG?")
save_message("assistant", "RAG means Retrieval-Augmented Generation.")

history = get_chat_history()

for role, message in history:
    print(f"{role}: {message}")
