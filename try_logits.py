"""First contact with LLM"""

import numpy as np
from llm_sdk import Small_LLM_Model


model = Small_LLM_Model()
ids: list[int] = model.encode("Hello").tolist()[0]
print("IDs de 'Hello' :", ids)
logits_list: list[float] = model.get_logits_from_input_ids(ids)
logits = np.asarray(logits_list, dtype=np.float32)   # liste -> tableau numpy
print("Taille du vocabulaire :", len(logits))
shifted = logits - np.max(logits)        # évite les débordements de exp()
probs = np.exp(shifted) / np.sum(np.exp(shifted))
top5 = np.argsort(logits)[::-1][:5]
for token_id in top5:
    text = model.decode([int(token_id)])   # decode attend une LISTE d'IDs
    print(f"id={int(token_id):6d}  p={probs[token_id]:.3f}  token={text!r}")

