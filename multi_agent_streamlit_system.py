import streamlit as st
import time

class Agent:
    def __init__(self, name):
        self.name = name

class OrchestratorAgent(Agent):
    def __init__(self):
        super().__init__("OrchestratorAgent")

    def route_query(self, query):
        query_lower = query.lower()
        if "stock" in query_lower or "product" in query_lower or "catalog" in query_lower:
            return "ProductCatalogAgent"
        elif "billing" in query_lower or "support" in query_lower or "returns" in query_lower:
            return "CustomerSupportAgent"
        elif "track" in query_lower or "package" in query_lower or "order" in query_lower or "shipping" in query_lower:
            return "ShippingInfoAgent"
        elif "status" in query_lower:
            return "ShippingStatusAgent"
        else:
            return "GeneralAgent"

class ProductCatalogAgent(Agent):
    def __init__(self):
        super().__init__("ProductCatalogAgent")

    def handle_query(self, query):
        return f"Product Catalog Agent handled the query: '{query}'. It could check product stock levels, pricing, or product details here."

class CustomerSupportAgent(Agent):
    def __init__(self):
        super().__init__("CustomerSupportAgent")

    def handle_query(self, query):
        return f"Customer Support Agent handled the query: '{query}'. It could assist with billing issues, returns, or general customer inquiries here."

class ShippingInfoAgent(Agent):
    def __init__(self):
        super().__init__("ShippingInfoAgent")

    def handle_query(self, query):
        return f"Shipping Info Agent handled the query: '{query}'. It could provide real-time tracking information or order details."

class ShippingStatusAgent(Agent):
    def __init__(self):
        super().__init__("ShippingStatusAgent")
    
    def handle_query(self, query):
        return f"Shipping Status Agent handled the query: '{query}'. It could provide the current status of your shipment."

class GeneralAgent(Agent):
    def __init__(self):
        super().__init__("GeneralAgent")

    def handle_query(self, query):
        return f"General Agent handled the query: '{query}'. This agent is for general, unspecific queries."

orchestrator = OrchestratorAgent()
product_agent = ProductCatalogAgent()
customer_agent = CustomerSupportAgent()
shipping_info_agent = ShippingInfoAgent()
shipping_status_agent = ShippingStatusAgent()
general_agent = GeneralAgent()

st.set_page_config(page_title="Multi-Agent System")
st.title("Multi-Agent System")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What do you need assistance with?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Processing..."):
            st.markdown(f"**Orchestrator Agent:** Routing query to the best agent...")
            time.sleep(1) 
            
            destination_agent = orchestrator.route_query(prompt)
            st.markdown(f"**Orchestrator Agent:** The query is routed to the `{destination_agent}`.")
            time.sleep(1) 

            if destination_agent == "ProductCatalogAgent":
                response = product_agent.handle_query(prompt)
            elif destination_agent == "CustomerSupportAgent":
                response = customer_agent.handle_query(prompt)
            elif destination_agent == "ShippingInfoAgent":
                response = shipping_info_agent.handle_query(prompt)
            elif destination_agent == "ShippingStatusAgent":
                response = shipping_status_agent.handle_query(prompt)
            else:
                response = general_agent.handle_query(prompt)
            
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
