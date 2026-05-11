Copy-on-Write Memory Management with AI-Based Optimization

Introduction

This project demonstrates the concept of Copy-on-Write (COW) memory management used in modern operating systems. The project compares traditional memory copying techniques with optimized Copy-on-Write implementation and analyzes their performance in terms of memory usage and execution time.

The implementation is developed using Python in a Linux-based environment through WSL (Windows Subsystem for Linux). Performance analysis is performed using graphical visualization techniques.

In addition to traditional Copy-on-Write implementation, this project introduces an AI-based enhancement using a Decision Tree model. The AI system predicts whether memory modification is likely to occur and makes intelligent decisions regarding memory allocation.

Features

* Traditional memory copying implementation
* Copy-on-Write implementation using Linux fork()
* AI-enhanced Copy-on-Write optimization
* Performance comparison using memory and execution time
* Graphical visualization of results
* Experimental analysis with different input sizes

Technologies Used

* Python
* Linux / WSL
* Matplotlib
* Psutil
* Scikit-learn

Project Components

* `nocow.py` – Traditional memory copying
* `cow.py` – Copy-on-Write implementation
* `aicow.py` – AI + Copy-on-Write implementation
* `experiment.py` – Performance analysis and graph generation

Outcome
The project demonstrates that Copy-on-Write significantly improves memory efficiency and execution performance compared to traditional copying methods. The AI-enhanced approach further introduces intelligent optimization techniques for modern memory management systems.
