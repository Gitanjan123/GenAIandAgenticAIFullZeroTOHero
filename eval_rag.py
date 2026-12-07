from pdf_rag import retrieve,answer

# Fill with your pdf's questions and the page where the answer is marked

TEST_SET=[
    {"question": "REPLACE with question 1", "page":3},
    {"question": "REPLACE with question 2", "page":2}
    #add 8-10 total
]

def evaluate():

    hits_found=0
    for item in TEST_SET:
        hits=retrieve(item["question"])
        pages={meta["page"] for _,meta,_ in hits} # text metadata and the score
        ok=item["page"] in pages
        hits_found+=ok
        print(f"{'PASS' if ok else 'FAIL'} | {item['question']} | expected p {item['page']}, got {sorted(pages)}")
    rate=hits_found/len(TEST_SET)
    print(f"\n Retrieval hit rate:{rate:.0%} ({hits_found}/{len(TEST_SET)})")

def check_out_of_scope():
    off_topic=["who won the 2018 world cup?", "what is the capital of Japan?"]
    for q in off_topic:
        print(f"\nQ:{q}\nA:{answer(q)}")

if __name__=="__main__":
    evaluate()
    check_out_of_scope()