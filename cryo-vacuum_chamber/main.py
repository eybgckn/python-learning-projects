import threading, time, queue, random

data_queue = queue.Queue(maxsize=20)

class VacuumChamber:
    def __init__(self):
        self.pressure = 1000.0
        self.pressure_locker = threading.Lock()

    def change_pressure(self, amount):
        self.pressure_locker.acquire()
        self.pressure += amount
        self.pressure_locker.release()

# Thread section

def pump_worker(target_chamber):
    while True:
        time.sleep(0.5)
        target_chamber.change_pressure(-10)

def leakage(target_chamber):
    while True:
        time.sleep(random.uniform(1, 3))
        leakage_p_mbar = random.uniform(0.1,100.0)
        target_chamber.change_pressure(leakage_p_mbar)

        print(f">> [ALERT] LEAKAGE DETECTED! ---> +{leakage_p_mbar:.2f}")
def sensor_reader(target_chamber):
    while True:
        try:
            instant_p_mbar = target_chamber.pressure
            data_queue.put(instant_p_mbar, block=False)
            time.sleep(0.1)
        except queue.Full:
            print(f"{target_chamber} full. Overflow detected.")


def sensor_logger(target_chamber):
     buffer = []
     while True:
        data_obtnd = data_queue.get()
        buffer.append(data_obtnd)
        if len(buffer) >= 5:
            print(f"\n Flush \n {buffer}")
            time.sleep(0.1)
            buffer.clear()
        data_queue.task_done()
     
if __name__ == '__main__':

    main_chamber = VacuumChamber()
    islem_pompa = threading.Thread(target=pump_worker, args=(main_chamber,), daemon=True)
    islem_sızıntı = threading.Thread(target=leakage, args=(main_chamber,), daemon=True)
    islem_sensor = threading.Thread(target=sensor_reader, args=(main_chamber,), daemon=True)
    islem_log = threading.Thread(target=sensor_logger, args=(main_chamber,), daemon=True)
    
    islem_pompa.start()
    islem_sızıntı.start()
    islem_sensor.start()
    islem_log.start()

    try:
        print("Sistem start. To stop --> Ctrl + C")
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("System shutted down.")


