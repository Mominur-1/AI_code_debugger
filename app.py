import streamlit as st
from api_caling import error_finding, solution_generator
from PIL import Image

st.title("Code Debugger", anchor=False)
st.write("Upload the image of your code error")
st.divider()

with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(
        "Upload your code error image",
        type=["png", "jpg", "jpeg"],
        accept_multiple_files=True,
        help="Upload a screenshot of your code with errors"
        )
    
    pil_image = []

    for img in images:
        pil_image.append(Image.open(img))
    
    error_placeholder = st.empty()
    
    if images:
        st.subheader("Uploaded Images", anchor=False)
        col = st.columns(len(images))
        for idx, img in enumerate(images, start=1):
            with col[idx - 1]:
            # :02d formats the integer to be at least 2 digits wide, padding with leading zeros
                st.image(img, caption=f"Image: {idx:02d}")

    # Debugging Options
    debug_option = st.selectbox(
        "How you want to solve the problem",
        options=["Hints", "Solution with code"],
        index=None,
        help="Choose an option from the dropdown"   
    )


    button_clicked = st.button("Debug", type="primary")

    if button_clicked:
        
        if debug_option:
            if not images:
                error_placeholder.error("No images uploaded. Please upload at least one image of your code error.")
            else:
                error_placeholder.empty()  
        else:
            st.error("No option selected. Please choose an option from the dropdown.")
        
if button_clicked and debug_option and images:

    with st.container(border= True):
        st.subheader("The Issue:",anchor=False)
        with st.spinner("Analyzing the uploaded images for errors..."):
            error_analysis = error_finding(pil_image, debug_option)
            st.markdown(error_analysis)

    with st.container(border= True):
        st.subheader("The Solution:",anchor=False)
        with st.spinner("Don't worry! AI is here to provide the solution"):
            solution = solution_generator(pil_image, debug_option)
            st.markdown(solution)