from tinyagent import LLM, TinyAgent

def main():
    agent = TinyAgent(LLM(model="gemma4:e4b"))
    result = agent.run("What is the capital of France?")
    print(result)


if __name__ == "__main__":
    main()
