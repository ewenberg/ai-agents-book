from tinyagent import TinyAgent, LLM

llm = LLM(model="gemma4:e4b")

agent = TinyAgent(llm=llm)
response = agent.run("What is 2 + 2?")

print("==============  Response =================")
print(response)

print("==============  Trajectory  =================")
agent.trajectory.show()

