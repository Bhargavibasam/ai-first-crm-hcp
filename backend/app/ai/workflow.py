from langgraph.graph import StateGraph, END

from app.ai.state import InteractionState
from app.ai.extractor import extract_interaction
from app.ai.router import detect_intent

from app.tools.log_interaction import log_interaction
from app.tools.edit_interaction import edit_interaction
from app.tools.search_interaction import search_interaction
from app.tools.summarize_interaction import summarize_interaction
from app.tools.followup_suggestion import followup_suggestion


def router_node(state: InteractionState):

    result = detect_intent(
        state["user_message"]
    )

    state["intent"] = result["intent"]


    if result["intent"] == "EDIT_INTERACTION":

        state["interaction_id"] = result["interaction_id"]

        state["edit_field"] = result["field"]

        state["edit_value"] = result["value"]



    if result["intent"] == "SEARCH_INTERACTION":

        state["search_hcp"] = result.get(
            "hcp_name",
            ""
        )

        state["search_topic"] = result.get(
            "topic",
            ""
        )



    if result["intent"] == "SUMMARIZE_INTERACTION":

        state["interaction_id"] = result["interaction_id"]
    if result["intent"] == "FOLLOWUP_SUGGESTION":
        state["interaction_id"] = result["interaction_id"]


    return state



def extract_node(state: InteractionState):

    extracted = extract_interaction(
        state["user_message"]
    )

    state["extracted_data"] = extracted

    return state



def validate_node(state: InteractionState):

    data = state["extracted_data"]


    required_fields = [
        "hcp_name",
        "interaction_type",
        "summary"
    ]


    state["validation_status"] = all(
        data.get(field)
        for field in required_fields
    )


    return state



def save_node(state: InteractionState):

    saved = log_interaction(
        state["extracted_data"]
    )


    state["saved_record"] = saved


    return state



def edit_node(state: InteractionState):

    result = edit_interaction(

        state["interaction_id"],

        state["edit_field"],

        state["edit_value"]

    )


    state["tool_result"] = result


    return state


def decide_next_step(state):

    if state["intent"] == "EDIT_INTERACTION":

        return "edit"


    if state["intent"] == "SEARCH_INTERACTION":

        return "search"


    if state["intent"] == "SUMMARIZE_INTERACTION":

        return "summarize"
    if state["intent"] == "FOLLOWUP_SUGGESTION":

        return "followup"



    return "extract"



graph_builder = StateGraph(
    InteractionState
)
def search_node(state):

    result = search_interaction(

        state.get("search_hcp"),

        state.get("search_topic")

    )


    state["tool_result"] = result


    return state
def summarize_node(state):

    result = summarize_interaction(

        state["interaction_id"]

    )


    state["tool_result"] = result


    return state
def followup_node(state: InteractionState):

    result = followup_suggestion(

        state["interaction_id"]

    )


    state["tool_result"] = result


    return state


# Nodes

graph_builder.add_node(
    "router",
    router_node
)


graph_builder.add_node(
    "extract",
    extract_node
)


graph_builder.add_node(
    "validate",
    validate_node
)


graph_builder.add_node(
    "save",
    save_node
)


graph_builder.add_node(
    "edit",
    edit_node
)
graph_builder.add_node(
    "search",
    search_node
)

graph_builder.add_node(
    "summarize",
    summarize_node
)
graph_builder.add_node(
    "followup",
    followup_node
)

# Flow

graph_builder.set_entry_point(
    "router"
)


graph_builder.add_conditional_edges(

    "router",

    decide_next_step,

    {

        "extract":"extract",

        "edit":"edit",
        "search":"search",
        "summarize":"summarize",
        "followup":"followup"


    }

)



graph_builder.add_edge(
    "extract",
    "validate"
)


graph_builder.add_edge(
    "validate",
    "save"
)


graph_builder.add_edge(
    "save",
    END
)


graph_builder.add_edge(
    "edit",
    END
)
graph_builder.add_edge(
    "followup",
    END
)



graph = graph_builder.compile()