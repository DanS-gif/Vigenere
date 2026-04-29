import streamlit as st

# --- FUNÇÕES DE LÓGICA (Mantidas do original) ---

def vigenere_encrypt(message, key):
    encrypted_message = []
    key = key.upper()
    key_length = len(key)
    # Filtra apenas letras da chave para evitar erros de cálculo
    key_cleaned = [ord(i) for i in key if i.isalpha()]
    if not key_cleaned: return message 
    
    message_upper = message.upper()
    
    key_index = 0
    for i in range(len(message)):
        if message[i].isalpha():
            # Cálculo: (Mensagem + Chave) % 26
            value = (ord(message_upper[i]) - 65 + key_cleaned[key_index % len(key_cleaned)] - 65) % 26
            encrypted_message.append(chr(value + 65))
            key_index += 1
        else:
            encrypted_message.append(message[i])

    return ''.join(encrypted_message)

def vigenere_decrypt(ciphertext, key):
    decrypted_message = []
    key = key.upper()
    key_cleaned = [ord(i) for i in key if i.isalpha()]
    if not key_cleaned: return ciphertext
    
    ciphertext_upper = ciphertext.upper()
    
    key_index = 0
    for i in range(len(ciphertext)):
        if ciphertext[i].isalpha():
            # Cálculo: (Cifra - Chave) % 26
            value = (ord(ciphertext_upper[i]) - 65 - (key_cleaned[key_index % len(key_cleaned)] - 65)) % 26
            decrypted_message.append(chr(value + 65))
            key_index += 1
        else:
            decrypted_message.append(ciphertext[i])

    return ''.join(decrypted_message)

# --- INTERFACE STREAMLIT ---

def main():
    st.set_page_config(page_title="Cifra de Vigenère", page_icon="🔐")
    
    st.title("🔐 Cifra de Vigenère")
    st.markdown("""
    Esta ferramenta permite criptografar e decriptografar mensagens utilizando a clássica **Cifra de Vigenère**.
    """)

    # Sidebar para configurações
    st.sidebar.header("Configurações")
    modo = st.sidebar.radio("Escolha a operação:", ["Criptografar", "Decriptografar"])

    # Área principal de entrada
    col1, col2 = st.columns(2)
    
    with col1:
        message = st.text_area("Mensagem:", placeholder="Digite o texto aqui...")
    
    with col2:
        key = st.text_input("Chave (Palavra):", placeholder="Ex: BANANA")

    if st.button(f"Executar {modo}"):
        if message and key:
            if modo == "Criptografar":
                resultado = vigenere_encrypt(message, key)
                st.subheader("Resultado Criptografado:")
            else:
                resultado = vigenere_decrypt(message, key)
                st.subheader("Resultado Decriptografado:")
            
            st.code(resultado, language=None)
            st.balloons()
        else:
            st.warning("Por favor, preencha tanto a mensagem quanto a chave.")

    # Rodapé informativo
    st.divider()
    with st.expander("O que é a Cifra de Vigenère?"):
        st.write("""
        A cifra de Vigenère é um método de criptografia que utiliza uma série de diferentes cifras de César 
        baseadas nas letras de uma palavra-chave. É um exemplo de substituição polialfabética.
        """)

if __name__ == "__main__":
    main()