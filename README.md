# 🧵 Fabric Defect Detection using YOLOv8


## 📄 Overview
This project focuses on developing an AI-based system for detecting defects in fabric images.  
The main goal is to assist the garment and textile industries in automating the quality control process by identifying defective areas in fabric surfaces efficiently and accurately.

---

## Objectives
- Detect and classify fabric defects automatically using computer vision and deep learning.
- Reduce time and manual labor in the fabric inspection process.
- Improve quality control and production efficiency in textile industries.
- Contribute to smart manufacturing and AI integration in the garment sector.

---

## Technologies Used
- **Programming Language:** Python    
- **Model:** YOLOv8  
- **Libraries:** OpenCV, NumPy, Pandas, Matplotlib  
- **Environment:** Google Colab  

---

## 🗂️ Dataset
- **Source:** (Add dataset source — e.g., custom dataset )  
- **Number of Classes:** e.g., Defective, Non-Defective  
- **Input Size:** 224x224   
- **Format:** Images labeled by defect types  

---


### YOLOv8 Configuration 
- **Base Model:** `yolov8n.pt` / `yolov8m.pt` (depending on dataset size)  
- **Image Size:** 640x640  
- **Batch Size:** 8 / 16  
- **Epochs:** 100–150  
- **Optimizer:** SGD / AdamW  
- **Learning Rate:** 0.001  
- **Classes:** 2 (Defective, Non-Defective)  
- **Data YAML Example:**
  ```yaml
  train: ./data/train/images
  val: ./data/val/images
  nc: 2
  names: ['Defective', 'Non-Defective']



---

## Key Features
- Real-time fabric defect detection  
- Visual defect localization on images  
- Easy integration into industrial quality control pipelines  
- Scalable for large dataset and production use  

---

## Future Improvements
- Train with larger and more diverse datasets  
- Improve accuracy with advanced deep learning architectures  
- Deploy model using a web or mobile application  
- Integrate with IoT-based textile inspection systems  

---

## Conclusion
This project demonstrates how artificial intelligence can automate and enhance fabric defect detection, saving time and improving accuracy.  
With further research and optimization, this technology can play a vital role in the modernization of the garment and textile industry.

---

## Author
**Md. Rasel Sarker**  
Email: [rasel.sarker6933@gmail.com](mailto:rasel.sarker6933@gmail.com)  


<h1 align="center">
 <h2><img src = "https://media2.giphy.com/media/QssGEmpkyEOhBCb7e1/giphy.gif?cid=ecf05e47a0n3gi1bfqntqmob8g9aid1oyj2wr3ds3mg700bl&rid=giphy.gif" width=30px valign="bottom"> 🌐 Connect with Me:</h2>
</h1>

<p align="center">
  <a href="mailto:rasel.sarker6933@gmail.com"><img src="https://img.shields.io/badge/Email-rasel.sarker6933@gmail.com-blue?style=flat-square&logo=gmail"></a>
  <a href="https://github.com/raselsarker69"><img src="https://img.shields.io/badge/GitHub-%40Raselsarker-lightgrey?style=flat-square&logo=github"></a>
  <a href="https://www.linkedin.com/in/rasel-sarker-405160227/"><img src="https://img.shields.io/badge/LinkedIn-Rasel%20Sarker-blue?style=flat-square&logo=linkedin"></a>
  <a href="https://www.facebook.com/mdrasel.sarker.7773631"><img src="https://img.shields.io/badge/Facebook-%40Raselsarker-blue?style=flat-square&logo=facebook"></a>
  <a href="https://www.kaggle.com/mdraselsarker"><img src="https://img.shields.io/badge/Kaggle-%40Raselsarker-blue?style=flat-square&logo=kaggle"></a>
  <a href="https://www.youtube.com/@raselsarker69"><img src="https://img.shields.io/badge/YouTube-Rasel%20Sarker-red?style=flat-square&logo=youtube"></a>
  <a href="https://www.facebook.com/groups/832585175685301"><img src="https://img.shields.io/badge/Facebook%20Group-Rasel%20Sarker%20Group-blue?style=flat-square&logo=facebook"></a>
  <br>
  <img src="https://img.shields.io/badge/Phone-%2B8801581528651-green?style=flat-square&logo=whatsapp">
</p>


---

<div align="center">

Thank you for visiting my repository. I hope these projects inspire and guide your learning journey!

---

Feel free to explore, learn, and build upon these projects. Happy coding!<br>

&copy; 2025 Fabric Defect Detection projects.

</div>

---
