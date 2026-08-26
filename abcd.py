import streamlit as st
import requests
import random
from urllib.parse import quote


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Image Generator",
    page_icon="🎨",
    layout="centered"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        margin-bottom: 10px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        margin-bottom: 30px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# TITLE
# ============================================================

st.markdown(
    '<div class="main-title">🎨 AI Image Generator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Generate AI images from your text prompt'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# INPUT
# ============================================================

prompt = st.text_input(
    "📝 Enter your prompt",
    placeholder="Example: A futuristic city at sunset"
)


# ============================================================
# GENERATE IMAGE BUTTON
# ============================================================

generate = st.button(
    "✨ Generate Image",
    use_container_width=True
)


# ============================================================
# IMAGE GENERATION
# ============================================================

if generate:

    # Check whether prompt is empty
    if not prompt.strip():

        st.warning(
            "⚠️ Please enter a prompt before generating an image."
        )

    else:

        # Generate random seed
        seed = random.randint(1, 100000)

        # Encode prompt
        encoded_prompt = quote(prompt)

        # Pollinations AI URL
        url = (
            "https://image.pollinations.ai/prompt/"
            + encoded_prompt
            + "?model=turbo"
            + "&seed="
            + str(seed)
        )

        # Show loading message
        with st.spinner("🎨 Generating your image..."):

            try:

                # Send request
                response = requests.get(
                    url,
                    timeout=180
                )

                # Check response
                if response.status_code == 200:

                    # Get image bytes
                    image_data = response.content

                    # Check that something was returned
                    if len(image_data) == 0:

                        st.error(
                            "❌ The server returned an empty image."
                        )

                    else:

                        # Save image in Streamlit session
                        st.session_state["image_data"] = image_data
                        st.session_state["prompt"] = prompt
                        st.session_state["seed"] = seed

                        st.success(
                            "✅ Image generated successfully!"
                        )

                else:

                    st.error(
                        "❌ Image generation failed.\n\n"
                        f"HTTP Status Code: {response.status_code}"
                    )

            except requests.exceptions.Timeout:

                st.error(
                    "⏱️ Request timed out. "
                    "Please try generating the image again."
                )

            except requests.exceptions.ConnectionError:

                st.error(
                    "🌐 Could not connect to the image generation "
                    "server. Please check your internet connection."
                )

            except requests.exceptions.RequestException as e:

                st.error(
                    f"❌ Request error: {e}"
                )

            except Exception as e:

                st.error(
                    f"❌ Unexpected error: {e}"
                )


# ============================================================
# DISPLAY GENERATED IMAGE
# ============================================================

if "image_data" in st.session_state:

    st.divider()

    st.subheader("🖼️ Generated Image")

    # Display image
    st.image(
        st.session_state["image_data"],
        use_container_width=True
    )

    # Display prompt
    st.write(
        "**Prompt:**",
        st.session_state["prompt"]
    )

    # Display seed
    st.caption(
        f"Random Seed: {st.session_state['seed']}"
    )

    st.divider()

    # ========================================================
    # DOWNLOAD BUTTON
    # ========================================================

    st.download_button(
        label="⬇️ Download Image",
        data=st.session_state["image_data"],
        file_name="generated_image.png",
        mime="image/png",
        use_container_width=True
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "🎨 AI Image Generator • Powered by Pollinations AI "
)