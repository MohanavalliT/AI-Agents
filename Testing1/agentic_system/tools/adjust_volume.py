from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
import comtypes
import re

def parse_volume_value(val):
    if val is None:
        return None
    if isinstance(val, int):
        return val
    if isinstance(val, str):
        # Extract number from string like '50 percent', '50%', etc.
        match = re.search(r"(\d+)", val)
        if match:
            return int(match.group(1))
    return None

def run(volume: int = None, mute: bool = False, unmute: bool = False) -> str:
    try:
        # Handle string input for volume/mute/unmute
        if isinstance(volume, str):
            if 'mute' in volume.lower():
                mute = True
                volume = None
            elif 'unmute' in volume.lower():
                unmute = True
                volume = None
            else:
                volume = parse_volume_value(volume)
        if isinstance(mute, str):
            mute = mute.lower() in ["true", "1", "yes", "on", "mute"]
        if isinstance(unmute, str):
            unmute = unmute.lower() in ["true", "1", "yes", "on", "unmute"]
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(
            IAudioEndpointVolume._iid_, comtypes.CLSCTX_ALL, None)
        from comtypes import POINTER
        volume_interface = comtypes.cast(interface, POINTER(IAudioEndpointVolume))
        if mute:
            volume_interface.SetMute(1, None)
            return "System volume muted."
        if unmute:
            volume_interface.SetMute(0, None)
            return "System volume unmuted."
        if volume is not None:
            # volume: 0-100
            vol = float(volume) / 100.0
            volume_interface.SetMasterVolumeLevelScalar(vol, None)
            return f"System volume set to {volume}%"
        current_vol = int(volume_interface.GetMasterVolumeLevelScalar() * 100)
        is_muted = volume_interface.GetMute() == 1
        return f"Current volume: {current_vol}%. Muted: {is_muted}"
    except Exception as e:
        return f"Failed to adjust volume: {e}"
