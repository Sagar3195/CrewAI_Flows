from crewai.flow.flow import Flow, start, listen

# Define custom flow class
class MyFirstFlow(Flow):
    # Define the start_node/trigger node
    @start()
    def start_flow(self) -> str:
        return "Flow Started Successfully"
    
    # Make the second node and connect to the first node
    @listen(start_flow)
    def processing_node(self, node_output) -> str:
        print(f"Output from first node: {node_output}")
        return "Data Process Complete"
    
    # Make the third node and connect to the second node 
    @listen(processing_node)
    def flow_complete(self, node_ouput_2) -> str:
        print(f"Output from processing node: {node_ouput_2}")
        return "Flow Execution Complete"
    
if __name__=="__main__":
    # Create the flow 
    flow = MyFirstFlow()

    # Output returned by the last node of flow
    # execute the flow
    result = flow.kickoff()

    # plot the flow
    flow.plot("first_flow.html")

    #print the result
    print(f"Flow Result: {result}")

    
