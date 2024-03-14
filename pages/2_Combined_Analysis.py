import streamlit as st 
from PIL import Image
import plotly.figure_factory as ff
import plotly.subplots as sp
import plotly.graph_objs as go
import base64



# Set the page configuration
st.set_page_config(
    layout="wide",
    page_title='Combined Analysis'
)

# Add your logo to the sidebar
add_logo("cg_image.png")

# data = {
#     "100 Users": {
#         "Azure OpenAI":['2', '2', '2', '2', '2'],
#         "GCP VertexAI":['2', '0.6', '1', '2', '2'],
#         "AWS Bedrock":['6.4', '1.1', '0.6', '14.5', '0.1']
#     },
#     "500 Users":{
#         "Azure OpenAI":['2', '2', '2', '2', '2'],
#         "GCP VertexAI":['2', '2', '2', '2', '2'],
#         "AWS Bedrock":['32', '5.7', '1', '25', '0.5']
#     },
#     "1000 Users":{
#         "Azure OpenAI":['2', '2', '2', '2', '2'],
#         "GCP VertexAI":['2', '2', '2', '2', '2'],
#         "AWS Bedrock":['94', '12.5', '1.2', '33.5', '0.6']
#     }
# }
data = {
    "100 Users": {
        "Azure OpenAI":['2', '2', '2'],
        "GCP VertexAI":['2', '0.6', '1'],
        "AWS Bedrock":['6.4', '1.1', '0.6']
    },
    "500 Users":{
        "Azure OpenAI":['2', '2', '2'],
        "GCP VertexAI":['10', '3', '5'],
        "AWS Bedrock":['32', '5.7', '1']
    },
    "1000 Users":{
        "Azure OpenAI":['2', '2', '2'],
        "GCP VertexAI":['20', '6', '10'],
        "AWS Bedrock":['94', '12.5', '1.2']
    }
}


colors = {
    "Azure OpenAI":"Dark blue",
    "GCP VertexAI":"yellowgreen",
    "AWS Bedrock":"orange"
}

def main():
    st.markdown("<h1 style='text-align: center; color: #12ABDB;'>Combined Analysis</h1>", unsafe_allow_html=True)

    # Radio buttons for selecting the number of users
    num_users = st.radio("Select the number of users:", list(data.keys()))
    st.divider()
    st.write('**Scale for this graph: 1 Unit = 1000$')

    if num_users:
    # Create a Plotly bar chart
        sectors = list(data[num_users].keys())
        values = [data[num_users][sector] for sector in sectors]

        fig = sp.make_subplots(rows=1, cols=1)
        sector_totals = {}  # To store sector totals

        for sector, values in data[num_users].items():
            values = [float(val) for val in values]  # Convert strings to floats
            # fig.add_trace(go.Bar(x=['ML Platform', 'GenAI Services', 'Storage', 'Serverless Computing', 'Serving Services (UI)'], y=values, name=sector, marker_color=colors[sector]))
            fig.add_trace(go.Bar(x=['ML Platform', 'GenAI Services', 'Storage'], y=values, name=sector, marker_color=colors[sector]))
            sector_totals[sector] = sum(values)

        fig.update_layout(barmode="group", xaxis_title="Services", yaxis_title="Cost")

        # Plot the chart
        st.plotly_chart(fig, use_container_width=True)

        st.divider()
        # Display sector totals
        st.subheader("Total Cost by each service provider:")

        # Create a Markdown table
        table_data = "| Sector | Total Cost ( in $) |\n"
        table_data += "|--------|------------|\n"

        for sector, total in sector_totals.items():
            table_data += f"| {sector} | {total:.2f} |\n"

        st.markdown(table_data)


if __name__ == "__main__":
    main()
