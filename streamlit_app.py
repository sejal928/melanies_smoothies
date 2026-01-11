
import streamlit as st
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark.functions import col

st.title(":cup_with_straw: Customize Your Smoothie!")
st.write("Choose the fruits you would like to customize:")

Name_on_order = st.text_input("Name on smoothie:")
st.write("The name on smoothie will be:",Name_on_order)

# Dropdown for favorite fruit
option = st.selectbox(
    "What is your favorite fruit?",
    ("Banana", "Strawberry", "Peaches"),
    index=None,
    placeholder="Select your favorite fruit..."
)
if option:
    st.write("Your favorite fruit is:", option)

# Get Snowflake session
session = get_active_session()

# Fetch fruit options from Snowflake
my_dataframe = session.table("smoothies.public.fruit_options").select(col('FRUIT_NAME'))
fruit_list = [row[0] for row in my_dataframe.collect()]  # Convert to Python list

# Multiselect for ingredients

ingredients_list = st.multiselect(
    'Choose up to 5 ingredients:',
    fruit_list,
    max_selections=5  # ✅ correct parameter name
)


if ingredients_list:
    st.write("Selected ingredients:", ingredients_list)

    # Build comma-separated string
    ingredients_string = ', '.join(ingredients_list)

    st.write("Ingredients string:", ingredients_string)

    # Insert into orders table
    my_insert_stmt = f"""
        INSERT INTO smoothies.public.orders(ingredients,Name_on_order)
        VALUES ('{ingredients_string} ','{Name_on_order}')
    """
# st.write(my_insert_stmt)
# st.stop()
    
    time_to_insert = st.button('Submit Order')

    if time_to_insert:
        # Execute insert
        session.sql(my_insert_stmt).collect()
        st.success('Your Smoothie is ordered!', icon="✅")
