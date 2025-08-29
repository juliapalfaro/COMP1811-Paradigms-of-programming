## 📌 Project Overview  
This project was developed as part of the **COMP1811 (Paradigms of Programming) Python coursework**.  
It simulates a **social network** and provides features such as:  

- Reading a network of members and friendships from a text file  
- Recommending likely new friends based on the number of common connections  
- Analysing network statistics such as members with the least or no friends  
- Displaying indirect friend relationships  

The program is **object-oriented**, written in Python, and demonstrates the use of custom classes, data structures, file handling, and console-based interaction.  

---

## 🛠️ Features  
- **Load network data** from `.txt` files (`nw_data1.txt`, `nw_data2.txt`, `nw_data3.txt`)  
- **Display the social network** in a formatted style  
- **Friend recommendation**: suggests the member(s) with the most mutual friends  
- **Network statistics**:  
  - Count of friends per member  
  - Members with the least or no friends  
  - Indirect (friend-of-a-friend) relationships  
- **Error handling**: validation for inconsistent or invalid network data  

---

## 📂 Repository Structure  

```plaintext
COMP1811_PythonProject/
│── Coursework.py        # Main Python program (object-oriented implementation)
│── nw_data1.txt         # Test network file (small network)
│── nw_data2.txt         # Test network file (medium network)
│── nw_data3.txt         # Test network file (large network)
│── COMP1811_Spec.pdf    # Coursework specification
│── README.md            # Project documentation

`````

## 📌 Skills Demonstrated  
- Python programming with **OOP principles** (abstraction, encapsulation, inheritance)  
- File handling and validation  
- Graph representation of networks using data structures  
- Algorithm design for friend recommendation (mutual friend count)  
- White-box and black-box testing  
- Following **PEP8 coding standards**  

---

## 📈 Future Improvements  
- Implement weighted recommendations (e.g., based on frequency of interactions)  
- Add visualisation of the network graph  
- Extend to support larger datasets efficiently  
- Provide a GUI or web-based interface  
