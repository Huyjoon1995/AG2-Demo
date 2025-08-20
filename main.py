# main.py
from autogen import ConversableAgent, LLMConfig
from autogen.agentchat import initiate_group_chat
from autogen.agentchat.group.patterns import AutoPattern

# ----------------------------
# Configure LLM
# ----------------------------
llm_config = LLMConfig(api_type="openai", model="gpt-4o-mini")

# ----------------------------
# Define agents
# ----------------------------
triage_agent = ConversableAgent(
    name="triage_agent",
    system_message="""
You are a triage agent. For each user query:
- If technical (hardware/software), route to 'tech_agent'.
- Otherwise (billing, account, subscription, general), route to 'general_agent'.
Do not provide answers yourself, only route by name.
""",
    llm_config=llm_config
)

tech_agent = ConversableAgent(
    name="tech_agent",
    system_message="You solve technical problems like software bugs and hardware issues.",
    llm_config=llm_config
)

general_agent = ConversableAgent(
    name="general_agent",
    system_message="You handle general, non-technical support questions (billing, accounts, settings, etc.).",
    llm_config=llm_config
)

# ----------------------------
# User agent (manual input)
# ----------------------------
user = ConversableAgent(name="user", human_input_mode="ALWAYS")

# ----------------------------
# Setup AutoPattern
# ----------------------------
pattern = AutoPattern(
    initial_agent=triage_agent,
    agents=[triage_agent, tech_agent, general_agent],
    user_agent=user,
    group_manager_args={"llm_config": llm_config}
)

# ----------------------------
# Context tracking
# ----------------------------
context = {}

# ----------------------------
# Manual interactive loop
# ----------------------------
while True:
    msg = input("\nType your message (or 'exit' to quit): ")
    if msg.lower() == "exit":
        break

    result, context, last_agent = initiate_group_chat(
        pattern=pattern,
        messages=msg,
        max_rounds=10
    )

    # Print meaningful chat history
    for entry in getattr(result, "chat_history", []):
        sender = entry.get("sender", "unknown")
        text = entry.get("text", entry.get("content", ""))
        if text.strip():  # ignore empty responses
            print(f"{sender}: {text}")

    context["last_routed_agent"] = last_agent.name
    print("Last agent who handled request:", context["last_routed_agent"])
