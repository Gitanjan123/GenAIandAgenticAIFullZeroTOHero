from llm import ask

MAX_ROUNDS=2

def write_with_reflection(task:str)->str:
    draft=ask(f"Task:{task}\n write the best possible answer.", temperature=0.5)

    for round_no in range(1,MAX_ROUNDS+1):
        critique=ask(
            f"Task:{task}\n\nDraft:\n{draft}\n\n"
            "Critique this draft against the task.List concrete problems. "
            "If it is already good, reply with exactly: Ok",
            temperature=0, 
        )
        print(f"[round{round_no}] critique:{critique[:120]}")
        if critique.strip()=="OK":
            break
        draft=ask(
            f"Task:{task}\n\nDraft:\n{draft}\n\n{critique}\n\n"
            "Rewrite the draft fixing every problem. ",
            temperature=0.3,
        )
        return draft

if __name__=="__main__":
    print(write_with_reflection(
        "write a 3-sentence email to a customer apolozing for a late delivery, "
        "mentioning the new date 30 Nov 2026 and a 10% discount code SORRY10."
    ))