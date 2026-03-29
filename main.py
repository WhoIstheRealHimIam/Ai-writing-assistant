from groq2 import gen_response

def get_essay_details():
    print("====Ai writing assistant====")
    topic = input("\n Please provide a topic for the essay: ").strip()
    essay_type = input("\n Please specify the type of the essay: ").strip()

    lengths = ['300 words', '700 words', '1200 words', '2000']

    print("Select the essay word count: ")
    for i, l in enumerate(lengths, 1):
        print(f"{i}) {l}")
    try:
        idx = int(input(">").strip())

        length = lengths[idx - 1] if 1 <= idx <= len(lengths) else '300 words'
    except ValueError:
        print("error.")
        length = '300 words'
    target_aud = input("Target audience: ").strip()
    return {"topic": topic, "essay_type": essay_type, "length": length, "target_audience": target_aud}


def generate_essay(details):
    try:
        temp = float(input("Enter Temperature (0.1 structured , 0.7 creative): ").strip())
        if not (0.0 <= temp <= 1.0): raise ValueError
    except ValueError:
        print("Invalid temperature , using 0.4 as default.")
        temp = 0.4

    intro_p = f"Write an introduction for a {details['essay_type']} on the topic of {details['topic']} with length {details['length']}."
    intro = gen_response(intro_p , temperature=temp, max_tokens = 1024)
    print("\n ======Generated Essay Introduction=====\n")
    print(intro)


    print("\n Would u like the body to be written as a full draft or step by step?")
    print("1) Full draft \n 2) Step by step")
    choice = input(">").strip()


    if choice == '1':
        body_p = f"Write a full body for an essay on  {details['topic']} with the stance of {details['target_audience']}."
        body = gen_response(body_p , temperature=temp, max_tokens = 1024)
        print("\n ======Generated Full Body=====\n")
        print(body)
    else:
        step_p = f"Write a step by step arguments for an essay on {details['topic']} provide evidence and reasoning."
        body_step = gen_response(step_p, temperature=temp, max_tokens = 1024)
        print("\n =======Generated Step by Step Body=====\n")
        print(body_step)

    concl_p = f"Write a conclusion for an {details['essay_type']} about {details['topic']} with the stance of {details['target_audience']}."
    conclusion = gen_response(concl_p, temperature=temp, max_tokens = 1024)
    print("\n ======Generated Conclusion=====\n")
    print(conclusion)



def feedback():
    try:
        rating = int(input("\n Rate satisfaction(1-5): ").strip())
        if rating <1 or rating > 5:
            raise ValueError
    except ValueError:
        print("Invalid rating, using 3 as default")
        rating = 3

    if rating !=5 :
        feedback = input("Please provide feedback to help us improve: ").strip()
        print(f"Thank you for your feedback : {feedback}")
    else:
        print('Thank you for the positive rating!')


def run_activity():
    print("\n Welcome to the AI Writing Assistant! Let's get started.")
    details = get_essay_details()
    if not details['topic'] or not details['essay_type']:
        print("Please provide one of the above fields to continue.")
        return
    generate_essay(details)
    feedback()



if __name__ == "__main__":
    run_activity()
            