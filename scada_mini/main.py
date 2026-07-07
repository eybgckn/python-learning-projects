from time import sleep

class Equipment:
    def __init__(self, name, 
                 power_status=False, 
                 is_any_error=False, 
                 connection_status = True,
                 last_update = None,
                 dev_type ="General Hardware"):
        
        self.dev_name = name
        self.power_stat = power_status
        self.any_error = is_any_error
        self.conn_stat = connection_status
        self.l_update = last_update
        self.dev_type = dev_type

    def open(self, op = "OPEN"):
        if op == "OPEN":
            self.power_stat = True

    def close(self, cls = "CLOSE"):
        if cls == "CLOSE":
            self.power_stat = False

    def show_status(self):
        if self.power_stat == True:
            self.call_status = "OPEN"
        else:
            self.call_status = "CLOSE"
            
        print(f"[{self.dev_name} is {self.call_status}]")
        sleep(0.5)

    def change_err_st(self, err_status):
        self.any_error = err_status

    def connection_status(self, conn_stat):
        self.conn_stat = conn_stat
        if self.conn_stat == True:
            self.connection = "Connected"
        else:
            self.connection = "Disconnected"

        print(f"Connection status of[{self.dev_name}]: {self.connection} ")         
        sleep(0.5)
    #def update_status(self,):  # not ready for usage


class VaccPump(Equipment):

    def __init__(self, name, limit_tuple,
                  power_status=False,
                    is_any_error=False,
                      connection_status=True,
                        last_update=None):
        
        super().__init__(name, power_status,
                          is_any_error,
                            connection_status,
                              last_update,
                                dev_type = "Vacuum Pump")

        self.safety_limit = limit_tuple
        self.pressure = 0.0
        self.iso_valve_open = False
        self.rotor_rpm = 0.0
        self.current_draw = 0.0

    def valve_control(self, command):
        if command == "OPEN":
            self.iso_valve_open = True

        elif command == "CLOSED":
            self.iso_valve_open = False

    def update_p_mbar(self, new_p):
        self.pressure = new_p

        low, high = self.safety_limit

        if not low <= self.pressure <= high:
            self.change_err_st(True)

    def check_overload(self):
        if (self.rotor_rpm < 1000) and self.current_draw > 10:
            self.change_err_st(True)


class PowerSupply(Equipment):
    
    def __init__(self, name, max_current, power_status=False, is_any_error=False, connection_status=True, last_update=None):
        super().__init__(name, power_status, is_any_error, connection_status, last_update, dev_type = "Power Supply")

        self.setpoint_v = 0.0
        self.readback_v = 0.0
        self.current_limit = max_current    
        self.work_mode ="CV"

    def set_voltage(self,target_v):
        if (self.power_stat == True) and (self.any_error == False):
            self.setpoint_v = target_v
            print(f"[{self.dev_name}]Voltage set to: {self.setpoint_v}")

    def set_values(self, actual_v, actual_c):
        self.readback_v = actual_v
        self.readback_c = actual_c
        
        if self.readback_c > self.current_limit:
            self.change_err_st(True)
            

class ControlSystem:
    def __init__(self):
        self.device_list = []
        self.loop_mode = "Open-Loop"

    def add_device(self, dev_obj):
        self.device_list.append(dev_obj)

        print(f"CONNECTİON SUCCESFUL: [{dev_obj.dev_name}] added to system.")

    def InterlockScan(self):
        
        for dev in self.device_list:
            if dev.any_error == True:
                if self.loop_mode == "Open-Loop":
                    print(f"Izleme modunda hata tespit edildi:[{dev.dev_name}]")

                elif self.loop_mode == "Closed-Loop":
                    print(f"ABORT: ALL SYSTEM INTERLOCKED!!! in 3 seconds.")
                    sleep(2.95)
                    for d in self.device_list:
                        d.close()

                    break

mini_scada = ControlSystem()
turbo_molecular_pump = VaccPump("TMP",(1e-10, 1e-7))
TDK_power_suppy = PowerSupply("TDK_Lambda",24)
turbo_molecular_pump.open()
turbo_molecular_pump.show_status()
sleep(0.5)
TDK_power_suppy.open()
sleep(0.5)

mini_scada.add_device(turbo_molecular_pump)
sleep(0.5)
mini_scada.add_device(TDK_power_suppy)
sleep(0.5)

while True:

    print("[1]- Set  pressure value.")
    sleep(0.5)
    print("[2]- Set current (for pump)")
    sleep(0.5)
    print("[3]- Secuirty SCAN (INTERLOCK SCAN)")
    sleep(0.5)
    print("[4]- Change the LOOP Status")
    sleep(0.5)
    print("[5]- END UP THE SIMULATION ")
    sleep(0.5)

    menuChoice = input("Please enter your choice: ")
    sleep(0.5)

    if menuChoice == "1":
        p_mbar_val = float(input("Please Enter the value of pressure in mbar (ex:1e-10 or 0.0000000001):"))
        turbo_molecular_pump.update_p_mbar(p_mbar_val)
        
    elif menuChoice == "2":
        curr_val = float(input("Enter current value for the system (check error upper 24 Amperes):"))
        rot_rpm = float(input("Enter rotor RPM to check error loop (RPM < 1000 and current > 10):"))
        
        turbo_molecular_pump.current_draw = curr_val
        turbo_molecular_pump.rotor_rpm = rot_rpm
        turbo_molecular_pump.check_overload()

        TDK_power_suppy.set_values(actual_v =220, actual_c= curr_val )
        
    elif menuChoice == "3":
        mini_scada.InterlockScan()
        

    elif menuChoice == "4":
        loop_change = input("[1]-> Open-Loop\n[2]-> Closed Loop:")
        if loop_change == "1":
            mini_scada.loop_mode = "Open-Loop"
        elif loop_change == "2":
            mini_scada.loop_mode = "Closed-Loop"
        else:
            print("UNKOWN COMMEND")
            sleep(0.5)
    
    elif menuChoice == "5":
        sd_co = 5
        for i in range(sd_co):
            print(f"System Closing in {sd_co} seconds...")
            sd_co -= 1
            sleep(0.99)
        
        break
    else:
        print("UNKNOWN COMMEND.")

    