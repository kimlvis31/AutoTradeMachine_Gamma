# AutoTradeMachine_Gamma

This is the third version of the **Auto Trade Machine** project.

The main aspects of this version are:
- **Multiprocessing concept testing**
- **Market Data CRUD concept testing** (storing kline data in `.csv` format)
- **Minor GUI concept Demonstration** (login page, etc)

At this point, I had no clear understanding of how computationally intensive the final system would become.  
My first guess was that it would be pretty resource-heavy - at least to the point where running GUI, Binance API, Data Management, and Trade Decision Making all-together within a single process would slow down each other. This could compromise the system performance in terms of **timing accuracy** - how precisely it reads and analyzes market data, makes internal trading decisions, and executes those decisions.  

So I decided the best way was to make each **manager** into its own **process**, which communicate with one-another while remaining as independent as possible.  

Overall, this version is not *Efficient*, but was sufficient to provide an assurance of the system's architectural design.  

***Login Password is 'GammaBoi0723' (Case-Sensitive)***  

---

### 🗓️ Project Duration
**July 2023 – September 2023**

---

### 📄 Document Info
**Last Updated:** November 3rd, 2025  
**Author:** Bumsu Kim  
**Email:**  kimlvis31@gmail.com  
