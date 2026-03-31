import decman
import decman.plugins.pacman
import decman.plugins.systemd
import decman.plugins.aur
from decman import Module

# decman.plugins is a dict (shadows the package), so reach submodules via sys.modules.
# Attach decorator functions to the decman module object so class bodies can find them
# (decman is in exec's globals; class body name lookups only see globals, not exec locals).
decman.packages     = sys.modules['decman.plugins.pacman'].packages
decman.units        = sys.modules['decman.plugins.systemd'].units
decman.aur_packages = sys.modules['decman.plugins.aur'].packages

# ══════════════════════════════════════════════════════════════════
# DECMAN SOURCE — Nico's Arch (EndeavourOS) system declaration
# Run with: sudo decman --source ~/system-config/source.py  (first time)
#           sudo decman                                       (subsequent)
# ══════════════════════════════════════════════════════════════════


# ── BASE SYSTEM ───────────────────────────────────────────────────
class Base(Module):
    def __init__(self):
        super().__init__("base")

    @decman.packages
    def pkgs(self) -> set[str]:
        return {
            "base", "base-devel", "linux", "linux-firmware", "linux-headers",
            "intel-ucode", "sudo", "systemd-sysvcompat",
            "cryptsetup", "device-mapper", "lvm2", "mdadm", "dmraid",
            "dracut", "kernel-install-for-dracut",
            "efibootmgr", "efitools",
            "man-db", "man-pages", "texinfo",
            "less", "nano", "nano-syntax-highlighting",
            "diffutils", "which", "perl",
        }

    @decman.units
    def units(self) -> set[str]:
        return {"fstrim.timer"}


# ── ENDEAVOUROS ───────────────────────────────────────────────────
class EndeavourOS(Module):
    def __init__(self):
        super().__init__("endeavouros")

    @decman.packages
    def pkgs(self) -> set[str]:
        return {
            "endeavouros-branding", "endeavouros-keyring", "endeavouros-mirrorlist",
            "endeavouros-konsole-colors",
            "eos-apps-info", "eos-breeze-sddm", "eos-hooks", "eos-hwtool",
            "eos-log-tool", "eos-packagelist", "eos-quickstart",
            "eos-rankmirrors", "eos-settings-plasma",
            "welcome", "reflector", "reflector-simple",
        }


# ── KDE PLASMA ────────────────────────────────────────────────────
class KDE(Module):
    def __init__(self):
        super().__init__("kde")

    @decman.packages
    def pkgs(self) -> set[str]:
        return {
            # Core Plasma
            "plasma-desktop", "plasma-workspace", "plasma-x11-session",
            "plasma-nm", "plasma-pa", "plasma-disks", "plasma-keyboard",
            "plasma-systemmonitor", "plasma-browser-integration",
            "powerdevil", "power-profiles-daemon",
            "kdeplasma-addons", "kscreen", "kgamma",
            "kwallet-pam", "kwayland-integration",
            "kde-cli-tools", "kde-gtk-config",
            "breeze-gtk", "sddm-kcm", "bluedevil",
            # KDE apps
            "ark", "dolphin", "dolphin-plugins",
            "gwenview", "haruna", "kate", "kcalc",
            "kdegraphics-thumbnailers", "kdenetwork-filesharing",
            "kdeconnect", "kinfocenter", "kio-admin", "kio-extras", "kio-fuse",
            "konsole", "okular", "partitionmanager",
            "print-manager", "spectacle", "yakuake",
            "ffmpegthumbs", "kimageformats",
            "qt6-imageformats", "poppler-glib",
            # Thumbnail/media support
            "libgsf", "libopenraw",
        }

    @decman.units
    def units(self) -> set[str]:
        return {"sddm.service"}


# ── AUDIO ─────────────────────────────────────────────────────────
class Audio(Module):
    def __init__(self):
        super().__init__("audio")

    @decman.packages
    def pkgs(self) -> set[str]:
        return {
            "pipewire-alsa", "pipewire-jack", "pipewire-pulse",
            "wireplumber", "gst-plugin-pipewire",
            "alsa-firmware", "alsa-plugins", "alsa-utils",
            "pavucontrol", "rtkit", "sof-firmware",
        }


# ── NETWORK ───────────────────────────────────────────────────────
class Network(Module):
    def __init__(self):
        super().__init__("network")

    @decman.packages
    def pkgs(self) -> set[str]:
        return {
            "networkmanager", "networkmanager-openconnect", "networkmanager-openvpn",
            "iwd", "modemmanager", "usb_modeswitch", "xl2tpd",
            "bluez-utils",
            "dnsmasq", "nss-mdns", "ntp",
            "firewalld", "firewall-applet", "iptables-nft",
            "openssh", "wget", "whois", "bind",
            "nfs-utils", "rsync",
            "wireless-regdb", "ethtool", "inetutils", "netctl",
        }

    @decman.units
    def units(self) -> set[str]:
        return {
            "NetworkManager.service",
            "firewalld.service",
            "sshd.service",
        }


# ── STORAGE / FILESYSTEMS ─────────────────────────────────────────
class Storage(Module):
    def __init__(self):
        super().__init__("storage")

    @decman.packages
    def pkgs(self) -> set[str]:
        return {
            "btrfs-progs", "dosfstools", "e2fsprogs", "exfatprogs",
            "f2fs-tools", "jfsutils", "ntfs-3g", "nilfs-utils", "xfsprogs",
            "mtools", "hdparm", "smartmontools", "sg3_utils", "lsscsi",
            "timeshift",
        }


# ── INTEL HARDWARE ────────────────────────────────────────────────
class IntelHW(Module):
    def __init__(self):
        super().__init__("intel_hw")

    @decman.packages
    def pkgs(self) -> set[str]:
        return {
            "intel-media-driver", "libva-intel-driver", "vulkan-intel",
            "libcamera", "libcamera-tools",
            "mesa-utils",
            "xf86-input-libinput",
            "fwupd",
        }

    @decman.aur_packages
    def aur_pkgs(self) -> set[str]:
        return {"intel-ivsc-firmware"}


# ── FONTS ─────────────────────────────────────────────────────────
class Fonts(Module):
    def __init__(self):
        super().__init__("fonts")

    @decman.packages
    def pkgs(self) -> set[str]:
        return {
            "cantarell-fonts",
            "noto-fonts", "noto-fonts-cjk", "noto-fonts-emoji", "noto-fonts-extra",
            "ttf-bitstream-vera", "ttf-dejavu", "ttf-jetbrains-mono",
            "ttf-liberation", "ttf-opensans",
        }


# ── DEVELOPMENT ───────────────────────────────────────────────────
class Development(Module):
    def __init__(self):
        super().__init__("development")

    @decman.packages
    def pkgs(self) -> set[str]:
        return {
            "git", "cmake", "meld",
            "go",
            "emacs",
            "python", "python-pip", "python-packaging", "python-jinja",
            "python-jedi", "python-defusedxml", "python-openpyxl",
            "libvterm",  # for emacs vterm
        }


# ── APPLICATIONS ─────────────────────────────────────────────────
class Apps(Module):
    def __init__(self):
        super().__init__("apps")

    @decman.packages
    def pkgs(self) -> set[str]:
        return {
            "firefox",
            "foot", "xfce4-terminal", "xterm",
            "github-cli",
            "glances", "duf", "tldr",
            "unrar", "unzip",
            "xclip", "xdotool",
            "aspell", "bash-completion",
            "pacman-contrib", "pkgfile", "downgrade", "rebuild-detector",
            "plocate", "logrotate",
            "inxi", "hwinfo", "hwdetect", "dmidecode",
            "b43-fwcutter", "dialog",
            "gst-libav", "gst-plugin-va",
            "gst-plugins-bad", "gst-plugins-ugly",
            "libappindicator", "libdvdcss",
            "xdg-desktop-portal-kde", "xdg-user-dirs", "xdg-utils",
            "xsettingsd", "xorg-server", "xorg-xinit", "xorg-xinput",
            "xorg-xdpyinfo", "xorg-xrandr", "xorg-xkill", "xterm",
            "accountsservice", "upower", "haveged",
            "lsb-release", "s-nail", "ex-vi-compat",
            "usbutils", "v4l2loopback-dkms",
            "qemu-img",
            "texlive-basic", "texlive-latexextra", "texlive-latexrecommended",
        }

    @decman.aur_packages
    def aur_pkgs(self) -> set[str]:
        return {
            "brave-bin",
            "claude-code",
            "logseq-desktop-bin",
            "zoom",
            "decman",
        }


# ══════════════════════════════════════════════════════════════════
# ENABLE MODULES
# ══════════════════════════════════════════════════════════════════
# yay is self-managed — tell both plugins to leave it alone
if decman.aur:
    decman.aur.ignored_packages.add("yay")
if decman.pacman:
    decman.pacman.ignored_packages.add("yay")

decman.modules = [
    Base(),
    EndeavourOS(),
    KDE(),
    Audio(),
    Network(),
    Storage(),
    IntelHW(),
    Fonts(),
    Development(),
    Apps(),
]
