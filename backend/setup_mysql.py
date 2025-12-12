#!/usr/bin/env python3
"""
MySQL Setup and Configuration Script
Helps fix port conflicts, set root password, and test connections.
"""

import sys
import os
import subprocess
import platform

def print_header(title):
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def check_mysql_installed():
    """Check if MySQL is installed."""
    try:
        result = subprocess.run(['mysql', '--version'], 
                              capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print(f"✅ MySQL found: {result.stdout.strip()}")
            return True
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass
    
    print("❌ MySQL not found in PATH")
    return False

def check_port_in_use(port=3306):
    """Check if a port is in use."""
    import socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('127.0.0.1', port))
    sock.close()
    return result == 0

def find_mysql_config_file():
    """Find MySQL configuration file location."""
    system = platform.system()
    
    if system == "Windows":
        possible_paths = [
            r"C:\ProgramData\MySQL\MySQL Server 8.0\my.ini",
            r"C:\ProgramData\MySQL\MySQL Server 8.1\my.ini",
            r"C:\ProgramData\MySQL\MySQL Server 8.2\my.ini",
            r"C:\ProgramData\MySQL\MySQL Server 8.3\my.ini",
            r"C:\ProgramData\MySQL\MySQL Server 8.4\my.ini",
            r"C:\xampp\mysql\bin\my.ini",
            r"C:\wamp64\bin\mysql\mysql8.0.xx\my.ini",
        ]
    else:  # Linux/Mac
        possible_paths = [
            "/etc/mysql/my.cnf",
            "/etc/my.cnf",
            "/usr/local/mysql/my.cnf",
            "/opt/homebrew/etc/my.cnf",
        ]
    
    for path in possible_paths:
        if os.path.exists(path):
            return path
    
    return None

def fix_port_conflict():
    """Help user fix MySQL port conflicts."""
    print_header("MySQL Port Conflict Resolution")
    
    port = 3306
    if check_port_in_use(port):
        print(f"⚠️  Port {port} is currently in use")
        print("\nOptions:")
        print("1. Stop the service using port 3306")
        print("2. Change MySQL to use a different port (e.g., 3307)")
        
        choice = input("\nWould you like to change MySQL port to 3307? (y/n): ").lower()
        
        if choice == 'y':
            config_file = find_mysql_config_file()
            if config_file:
                print(f"\n📝 Found MySQL config: {config_file}")
                print("\nPlease manually edit the file and change:")
                print("  [mysqld]")
                print("  port = 3307")
                print("\nThen restart MySQL service.")
                
                if platform.system() == "Windows":
                    print("\nTo restart MySQL on Windows:")
                    print("  net stop MySQL80")
                    print("  net start MySQL80")
                    print("\nOr use Services app: services.msc")
                else:
                    print("\nTo restart MySQL on Linux/Mac:")
                    print("  sudo systemctl restart mysql")
                    print("  # or")
                    print("  sudo service mysql restart")
            else:
                print("\n❌ Could not find MySQL config file automatically.")
                print("Please locate your my.ini (Windows) or my.cnf (Linux/Mac) file")
                print("and add/change the port setting under [mysqld] section:")
                print("  port = 3307")
        else:
            print("\nPlease stop the service using port 3306 and try again.")
    else:
        print(f"✅ Port {port} is available")

def set_root_password():
    """Guide user to set MySQL root password."""
    print_header("MySQL Root Password Setup")
    
    print("To set or change MySQL root password, run these commands:")
    print("\n1. Login to MySQL (if you know current password):")
    print("   mysql -u root -p")
    print("\n2. Or if no password is set:")
    print("   mysql -u root")
    print("\n3. Then run this SQL command:")
    print("   ALTER USER 'root'@'localhost' IDENTIFIED BY 'your_new_password';")
    print("   FLUSH PRIVILEGES;")
    print("\n4. Update your .env file with:")
    print("   DB_PASSWORD=your_new_password")
    
    print("\n⚠️  If you forgot the root password, you'll need to:")
    print("   - Stop MySQL service")
    print("   - Start MySQL in safe mode")
    print("   - Reset password")
    print("   - See MySQL documentation for detailed steps")

def test_connection():
    """Test MySQL connection using config."""
    print_header("Testing MySQL Connection")
    
    try:
        sys.path.append(os.path.dirname(os.path.abspath(__file__)))
        from config import MAIN_DB
        import mysql.connector
        
        print(f"Attempting connection to:")
        print(f"  Host: {MAIN_DB['host']}")
        print(f"  Port: {MAIN_DB['port']}")
        print(f"  User: {MAIN_DB['user']}")
        print(f"  Database: {MAIN_DB['database']}")
        
        conn = mysql.connector.connect(
            host=MAIN_DB["host"],
            user=MAIN_DB["user"],
            password=MAIN_DB["password"],
            port=MAIN_DB["port"]
        )
        
        cur = conn.cursor()
        cur.execute("SELECT VERSION()")
        version = cur.fetchone()[0]
        cur.close()
        conn.close()
        
        print(f"\n✅ Connection successful! MySQL version: {version}")
        return True
        
    except mysql.connector.Error as err:
        print(f"\n❌ Connection failed: {err}")
        print("\nCommon issues:")
        print("1. MySQL service is not running")
        print("2. Wrong password in .env file")
        print("3. Wrong port number")
        print("4. Firewall blocking connection")
        return False
    except ImportError as e:
        print(f"\n❌ Could not import config: {e}")
        print("Make sure you have a .env file in the project root")
        return False
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        return False

def main():
    print_header("DreamHomeCDO MySQL Setup Assistant")
    
    # Check if MySQL is installed
    if not check_mysql_installed():
        print("\n📥 To install MySQL:")
        print("  Windows: Download MySQL Installer from https://dev.mysql.com/downloads/installer/")
        print("  Or use XAMPP/WAMP which includes MySQL")
        print("  Linux: sudo apt-get install mysql-server (Ubuntu/Debian)")
        print("  Mac: brew install mysql")
        return
    
    # Check port conflicts
    fix_port_conflict()
    
    # Guide for setting root password
    set_root_password()
    
    # Test connection
    print("\n")
    test_connection()
    
    print("\n" + "=" * 60)
    print("Next steps:")
    print("1. Ensure MySQL is running")
    print("2. Set root password and update .env file")
    print("3. Run: python backend/setup_database.py")
    print("4. Run: python backend/test_db_connection.py")
    print("=" * 60)

if __name__ == "__main__":
    main()
