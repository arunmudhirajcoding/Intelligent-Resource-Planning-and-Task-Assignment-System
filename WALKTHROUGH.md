# Walkthrough - Intelligent Resource Planning and Task Assignment System

I have successfully built the Intelligent Resource Planning and Task Assignment System. Below is a detailed explanation of every option and feature implemented in the system.

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have **Python 3.10.0+** and MySQL 8.0 installed. The following dependencies have been configured:
- `Django==4.0.0`: Modern web framework with full Python 3.10 support.
- `pymysql`: The driver for MySQL 8.0.
- `cryptography>=36.0.0`: Modern encryption support.

### 2. Default Admin Credentials
You can log in to the system using the following pre-created admin account:
- **Email:** `admin@admin@gmail.comexample.com`
- **Password:** `adminpassword`

---

## �‍💼 Admin Module: Detailed Explanation

### 1. Admin Dashboard
- **Total Users Card:** Displays the count of all registered developers/clients.
- **Total VMs Card:** Shows the total number of virtual machines configured in the system.
- **Allocated VMs Card:** Tracks how many VMs are currently tied to active projects.
- **Free VMs Card:** Highlights available resources ready for new assignments.
- **System Usage Analytics (Chart):** A bar chart visualizing the relationship between users and VM availability.
- **Recent Activity Logs:** A real-time feed showing actions taken by users (Logins, Uploads, Deletions).

### 2. User Management
- **Status (Active/Inactive):** Admins can "Pause" user access. If a user is deactivated, they cannot log in.
- **Activate/Deactivate Toggle:** A one-click button to grant or revoke system access.
- **Delete User:** Completely removes a user and their associated data from the system.

### 3. VM Management
- **Add New VM:** Configure the specifications of a new resource (Name, CPU Cores, RAM, Disk, Network).
- **VM List:** View all hardware assets and their current allocation status.
- **Delete VM:** Removes a VM from the pool. *Note: VMs currently allocated to files should be managed carefully.*

---

## 👨‍💻 User Module: Detailed Explanation

### 1. User Dashboard
- **Stat Cards:** Quick summary of your total uploads and active assigned resources.
- **Recent Uploads Table:** Shows your last 5 files, showing which VM the system "Recommended" for each.
- **Resource Usage (Doughnut Chart):** Visualizes the distribution of your project requirements.

### 2. Upload File (Intelligent Logic)
- **Project Type Selection:** Choose between IaaS, SaaS, or PaaS to help the system understand your compute priority.
- **File Selection:** Choose any file. The system will calculate its size.
- **Intelligent Recommendation:**
    - If your file is **> 10MB**, the system automatically picks a VM with the **Highest RAM**.
    - If project type is **IaaS**, the system prioritizes VMs with the **Highest CPU**.
    - Otherwise, it selects the most recently created available VM.
- **Encryption Step:** Before the file touches the disk, it is encrypted using a unique system-wide key.

### 3. My Files (View Files)
- **File History:** A searchable list of all your assets.
- **Download Securely:** When you click download, the system fetches the encrypted file, **decrypts it in memory**, and sends the original file back to you.
- **Delete File:** Permanently removes the encrypted asset and its database record.

---

## 📂 Project Structure Guide
- `accounts/`: Contains the logic for the custom user model and the `@role_required` security decorators.
- `adminpanel/`: Contains the templates and views for the custom administrative dashboard.
- `userpanel/`: Contains the user-specific dashboard and profile settings logic.
- `vm_management/`: Handles the database models and CRUD operations for Virtual Machines.
- `files/`: The core engine for file uploads, the **VM Recommendation Logic**, and the **Encryption Utility**.
- `media/encrypted_files/`: This is where your files are stored. If you try to open them directly from this folder, they will appear as randomized code (encrypted).

## ✅ Security Features
- **CSRF Protection:** Every form is protected against cross-site request forgery.
- **Role-Based Access:** A user cannot manually type "/admin-panel/" into the URL to gain access; they will be redirected back to their dashboard with an error message.
- **Fernet Encryption:** Uses a 128-bit key for high-speed, military-grade security.
