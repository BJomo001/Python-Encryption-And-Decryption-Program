# **🔐 Python Encryption And Decryption Program**

A Python-based encryption and decryption program designed to demonstrate how text can be securely transformed into an unreadable format and restored to its original form.

## **📌 About the Project**

The Python Encryption And Decryption Program is an educational Python project that demonstrates the fundamental concepts of data encryption and decryption.

The program allows users to encrypt messages into encoded text and decrypt previously encrypted messages back into their original readable format.

🎯 This project introduces basic cryptography concepts and highlights the importance of protecting sensitive information through encryption.

## **✨ Features**

- 🔒 **Text Encryption:** Converts readable text into an encrypted format.
- 🔓 **Text Decryption:** Restores encrypted text to its original readable form.
- 📝 **Message Handling:** Allows users to provide text for encryption and decryption.
- 🔄 **Two-Way Functionality:** Supports both encryption and decryption operations.
- 🐍 **Simple Implementation:** Developed using Python.

## **🛠️ Technologies Used**

- 🐍 Python 3
- 🔐 Python cryptography and string-processing techniques, as implemented in the source code.

## **📂 Project Structure**

```plaintext
Python-Encryption-And-Decryption-Program/
│
├── Main.py
├── README.md
└── LICENSE
```

## **⚙️ Getting Started**

Follow these steps to run the project locally.

### **Prerequisites**

You will need:

- Python 3 installed on your computer.
- Git installed on your computer.
- A code editor such as Visual Studio Code.

## **Installation**

### **1️⃣ Clone the Repository**

Open your terminal or command prompt and run:

```bash
git clone https://github.com/BJomo001/Python-Encryption-And-Decryption-Program.git
```

### **2️⃣ Navigate to the Project Directory**

```bash
cd Python-Encryption-And-Decryption-Program
```

### **3️⃣ Run the Program**

Execute the following command:

```bash
python Main.py
```

Alternatively, use:

```bash
python3 Main.py
```

## **💻 How It Works**

1. 🔤 The program initializes a character set containing uppercase letters, lowercase letters, numbers, punctuation marks, and spaces.
2. 🔑 It creates a copy of the character set to serve as the encryption key.
3. 🔀 The encryption key is randomly shuffled to generate a substitution mapping.
4. 🔒 The program prompts the user to enter text for encryption.
5. 🔄 Each character is replaced with its corresponding character in the shuffled key.
6. 🔓 The program performs the decryption process by reversing the character mapping.
7. 📄 The decrypted text is displayed in the terminal.

## **📸 Example Output**

```plaintext
Please enter the text you wish to encrypt: Hello World

Plain Text: Hello World
Encrypted Text: [Generated encrypted text]

Please enter the text you wish to decrypt (*From the program):
Decrypted Text: Hello World
```

**Note:** The encrypted output varies because the program generates a randomly shuffled key each time it runs.

## **⚠️ Important Notes**

- 🔀 The encryption key is randomly generated whenever the program starts.
- 🔑 The same encryption key is required to decrypt previously encrypted messages.
- 💾 The current implementation does not save the generated encryption key.
- 🔐 This is a basic substitution cipher intended for educational purposes.
- 🛡️ The encryption method is not suitable for protecting sensitive or confidential information.

## **🎓 Learning Objectives**

Through this project, you will explore:

- 🐍 Basic Python programming.
- 🔤 String manipulation.
- 📚 Python's built-in `random` module.
- 🔡 Python's `string` module.
- 🔄 Loops and conditional logic.
- 🔑 Character mapping and substitution ciphers.
- 🔐 Fundamental encryption and decryption concepts.

## **🛡️ Security and Ethical Use**

This project is developed strictly for educational purposes and learning basic cryptography concepts.

The substitution cipher used in this program is not considered secure by modern cryptographic standards.

🚫 Do not use this program to protect passwords, financial information, or other sensitive data.

## **🚀 Future Improvements**

Potential enhancements include:

- 🔑 Saving and loading encryption keys.
- 🔒 Implementing stronger encryption algorithms such as AES.
- 📁 Supporting encryption and decryption of files.
- 🖥️ Developing a graphical user interface (GUI).
- 📋 Adding an option to encrypt and decrypt multiple messages.
- ⚡ Improving error handling and input validation.

## **🤝 Contributing**

Contributions, suggestions, and feedback are welcome!

To contribute:

1. Fork this repository.
2. Create a new branch for your changes.
3. Commit your improvements.
4. Push your branch to GitHub.
5. Open a pull request describing your changes.

## **📜 License**

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for more information.

## **👨‍💻 Author**

**BJomo001**

🐙 GitHub: [@BJomo001](https://github.com/BJomo001?utm_source=chatgpt.com)

---

⭐ If you find this project interesting, consider giving the repository a star!

🔐 Learning Python. Exploring Cryptography. Building Secure Systems.
