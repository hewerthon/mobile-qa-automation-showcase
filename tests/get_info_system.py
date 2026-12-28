import json
import platform, socket, re, uuid, psutil
import logging
import subprocess


def getSystemInfo():
    try:
        info = {}
        info['platform'] = platform.system()
        info['platform-release'] = platform.release()
        info['platform-version'] = platform.version()
        info['architecture'] = platform.machine()
        info['hostname'] = socket.gethostname()
        info['ip-address'] = socket.gethostbyname(socket.gethostname())
        info['mac-address'] = ':'.join(re.findall('..', '%012x' % uuid.getnode()))
        info['processor'] = platform.processor()
        info['ram total'] = str(round(psutil.virtual_memory().total / (1024.0 ** 3))) + " GB"
        info['ram available'] = str(round(psutil.virtual_memory().available / (1024.0 ** 3))) + " GB"
        info['ram free'] = str(round(psutil.virtual_memory().free / (1024.0 ** 3))) + " GB"
        info['ram used'] = str(round(psutil.virtual_memory().used / (1024.0 ** 3))) + " GB"
        info['ram active'] = str(round(psutil.virtual_memory().active / (1024.0 ** 3))) + " GB"
        return json.dumps(info)
    except Exception as e:
        logging.exception(e)

    info_system = json.loads(getSystemInfo())
    print(info_system)


def getSystem():
    # Get process info
    ps = subprocess.Popen(['ps', '-caxm', '-orss,comm'], stdout=subprocess.PIPE).communicate()[0].decode()
    vm = subprocess.Popen(['vm_stat'], stdout=subprocess.PIPE).communicate()[0].decode()

    # Iterate processes
    processLines = ps.split('\n')
    sep = re.compile('[\s]+')
    rssTotal = 0  # kB
    for row in range(1, len(processLines)):
        rowText = processLines[row].strip()
        rowElements = sep.split(rowText)
        try:
            rss = float(rowElements[0]) * 1024
        except:
            rss = 0  # ignore...
        rssTotal += rss

    # Process vm_stat
    vmLines = vm.split('\n')
    sep = re.compile(':[\s]+')
    vmStats = {}
    for row in range(1, len(vmLines) - 2):
        rowText = vmLines[row].strip()
        rowElements = sep.split(rowText)
        vmStats[(rowElements[0])] = int(rowElements[1].strip('\.')) * 4096

    print('Wired Memory:\t\t%d MB' % (vmStats["Pages wired down"] / 1024 / 1024))
    print('Active Memory:\t\t%d MB' % (vmStats["Pages active"] / 1024 / 1024))
    print('Inactive Memory:\t%d MB' % (vmStats["Pages inactive"] / 1024 / 1024))
    print('Free Memory:\t\t%d MB' % (vmStats["Pages free"] / 1024 / 1024))
    print('Real Mem Total (ps):\t%.3f MB' % (rssTotal / 1024 / 1024))


print('\n Get info system: \n')
getSystem()
print('\n')