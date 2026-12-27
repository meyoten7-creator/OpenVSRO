"""The Linux build of the servers: writes build/linux/build.ninja from the source lists of targets.py.

    python3 Platform/Linux/build.py && ninja -f build/linux/build.ninja

GCC 14 or later is needed (docs/LINUX.md).
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
import targets  # noqa: E402

OUT = 'build/linux'
CXX = os.environ.get('CXX', 'g++-14')
FLAGS = ('-std=gnu++20 -O2 -g -pthread -fshort-wchar -fno-strict-aliasing -fwrapv -fno-enforce-eh-specs '
         '-fnon-call-exceptions -fasynchronous-unwind-tables -fno-delete-null-pointer-checks -fno-lifetime-dse '
         '-D_GLIBCXX_EXTERN_TEMPLATE=0 -D_GLIBCXX_ASSERTIONS -I%s/stl '
         '-DNDEBUG -DOPENVSRO_NO_UI -finput-charset=latin1 '
         '-fexec-charset=latin1 -IPlatform/Linux/include -IJMX_Library -IJMX_ServerFramework -IJMX_CommonServers '
         '-I. -Wall -Wno-unknown-pragmas -Wno-reorder -Wno-format -Wno-switch '
         '-Wno-multichar -Wno-sign-compare -Wno-invalid-offsetof -Wno-class-memaccess') % OUT
WRAP = ['__gxx_personality_v0', 'wcslen', 'wmemcpy', 'wmemmove', 'wmemset', 'wmemcmp', 'wmemchr']
LDFLAGS = '-pthread -rdynamic ' + ' '.join('-Wl,--wrap=' + w for w in WRAP)

# Sources with a Linux version of their own, or that have no use there.
REPLACED = {
    'JMX_Library/BSLib/BSDebug.cpp',        # BSDebugLinux.cpp
    'JMX_Library/BSLib/CrashReport.cpp',
    'JMX_ServerFramework/ServerFramework/CrashDump.cpp',        # CrashDumpLinux.cpp
    'JMX_Library/BSLib/SharedStl.cpp',      # a matter of the Windows build
}


# The platform sources of the servers alone.
SERVER_ONLY = ('CrashDumpLinux.cpp', 'Main.cpp')


def posix(sources):
    return [s for s in (f.replace('\\', '/') for f in sources) if s not in REPLACED]


def write(path, text):
    """Writes the file when its text is another one."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path) or open(path).read() != text:
        open(path, 'w').write(text)


class Ninja:
    def __init__(self):
        self.lines = ['cxx = ' + CXX, 'flags = ' + FLAGS, 'ldflags = ' + LDFLAGS,
                      'rule cc', '  command = $cxx $flags $extra -MMD -MF $out.d -c $in -o $out',
                      '  depfile = $out.d', '  deps = gcc', '  description = CC $in',
                      'rule pch', '  command = $cxx $flags $extra -MMD -MF $out.d -x c++-header -c $in -o $out',
                      '  depfile = $out.d', '  deps = gcc', '  description = PCH $in',
                      # Lua 5.1.4, as C.
                      'rule c', '  command = %s -O2 -g -pthread -fnon-call-exceptions -fexceptions -MMD -MF $out.d -c $in -o $out'
                      % CXX.replace('g++', 'gcc'), '  depfile = $out.d', '  deps = gcc', '  description = CC $in',
                      'rule ar', '  command = rm -f $out && ar rcs $out $in', '  description = AR $out',
                      'rule link', '  command = $cxx $ldflags $in $libs -o $out', '  description = LINK $out',
                      'rule test', '  command = $in > $out 2>&1 || (cat $out; rm -f $out; exit 1)',
                      '  description = TEST $in']

    def pch(self, name, header, extra=''):
        """The precompiled header of the header and toolset_linux.h, which every source has first."""
        path = '%s/pch/%s.h' % (OUT, name)
        text = '#include "toolset_linux.h"\n#include "%s"\n' % header
        write(path, text)
        self.lines += ['build %s.gch: pch %s' % (path, path)] + (['  extra = ' + extra] if extra else [])
        return path

    def cc(self, sources, extra='', folder='obj', pch=None):
        extra = ('-include %s ' % (pch or 'toolset_linux.h') + extra).strip()
        objs = []
        for s in sources:
            obj = '%s/%s/%s.o' % (OUT, folder, os.path.splitext(s)[0])
            if s.endswith('.c'):
                self.lines.append('build %s: c %s' % (obj, s))
            else:
                self.lines += ['build %s: cc %s%s' % (obj, s, ' | %s.gch' % pch if pch else ''), '  extra = ' + extra]
            objs.append(obj)
        return objs

    def build(self, rule, out, inputs, **variables):
        self.lines.append('build %s: %s %s' % (out, rule, ' '.join(inputs)))
        self.lines += ['  %s = %s' % kv for kv in variables.items()]
        return out


def main():
    # First: the first compile needs the headers, and Ninja knows of them from the compiler.
    subprocess.run([sys.executable, 'Platform/Linux/gen_stl.py', CXX, OUT + '/stl'], check=True)
    n = Ninja()
    platform = sorted('Platform/Linux/' + f for f in os.listdir('Platform/Linux') if f.endswith('.cpp')
                      and f not in SERVER_ONLY)
    # Asio is a header library; only this source sees it (targets.py).
    asio = '-DASIO_STANDALONE -DASIO_NO_DEPRECATED -isystem ThirdParty/asio-1.40.0/include'
    net = 'JMX_Library/BSNet/NetSocket.cpp'
    libs = [n.build('ar', OUT + '/lib/libbsnet.a',
                    n.cc([s for s in posix(targets.BSNET) if s != net]) + n.cc([net], asio)),
            n.build('ar', OUT + '/lib/libbslib.a', n.cc(posix(targets.BSLIB)))]
    # What has no window; WinMain.cpp is the main program of each server.
    def server(sources):
        return posix(f for f in sources if f not in targets.WINDOW_FILES)

    fw_pch = n.pch('framework', 'ServerFramework/Pch.h')
    libs.insert(0, n.build('ar', OUT + '/lib/libserverframework.a',
                           n.cc(sorted(set(server(targets.SRVFW) + server(targets.FW_MODULE))), pch=fw_pch)))
    # The libraries use each other.
    group = '-Wl,--start-group %s -Wl,--end-group -lodbc' % ' '.join(libs)
    # The platform objects go into every program as they are: one installs the fault handlers.
    base = n.cc(platform)
    tests = []
    # The network engine under load: not one of the tests, its output has rates.
    bench = n.build('link', OUT + '/tests/NetBench', n.cc(['tests/NetBench.cpp']) + base + ['|'] + libs, libs=group)
    for name in ('StlChecks', 'ThreadDep', 'LockFree', 'PointerContainers', 'ChunkPool', 'LinuxPlatform'):
        exe = n.build('link', '%s/tests/%s' % (OUT, name),
                      n.cc(['tests/%s.cpp' % name]) + base + ['|'] + libs, libs=group)
        tests.append(n.build('test', exe + '.txt', [exe]))
    main_objs = n.cc(['Platform/Linux/' + f for f in SERVER_ONLY], '-IPlatform/Linux')

    def exe(name, objs):
        n.build('link', '%s/bin/%s' % (OUT, name), objs + main_objs + base + ['|'] + libs, libs=group)
        n.lines.append('build %s: phony %s/bin/%s' % (name, OUT, name))
        return name

    servers = [exe(name, n.cc(['JMX_CommonServers/%s/WinMain.cpp' % name] + server(sources), pch=fw_pch)) for name, sources in (
        ('GatewayServer', targets.GATEWAY + targets.GATEWAY_CERT),
        ('DownloadServer', targets.DOWNLOAD),
        ('MachineManager', targets.MACHINE),
        ('CertificationServer', targets.CERT),
        ('FarmManager', targets.FARM),
        ('AgentServer', targets.AGENT),
        ('GlobalManager', targets.GLOBAL_APP + targets.GLOBAL_MAIN + targets.GLOBAL_EXE))]
    # The game's own servers. The sources of ServerCommon are compiled once, the others with the
    # define of their program (targets.py).
    game = '-ISilkroadOnline/Server'
    common = posix(targets.SERVER_COMMON)
    common_objs = dict(zip(common, n.cc(common, game, pch=n.pch('common', 'ServerCommon/Pch.h', game))))

    def game_objs(name, define, sources):
        # What is in the libraries comes from there. The objects keep their order, which is the
        # order their static objects are made in.
        sources = [s for s in server(sources) if s not in in_libs]
        own = [s for s in sources if s not in common_objs]
        flags = '-D%s %s' % (define, game)
        objs = dict(zip(own, n.cc(own, flags, 'obj/' + name, n.pch(name, name + '/Pch.h', flags))))
        return [objs.get(s) or common_objs[s] for s in sources]

    in_libs = set(server(targets.BSLIB + targets.BSNET + targets.SRVFW + targets.FW_MODULE))
    servers.append(exe('SR_ShardManager', game_objs('SR_ShardManager', 'SR_SHARDMANAGER', [
        'SilkroadOnline/Server/SR_ShardManager/WinMain.cpp'] + sum((lst for _, lst in targets.SHARD_PARTS), []))))
    gs_objs = game_objs('SR_GameServer', 'SR_GAMESERVER', targets.GS + targets.GS_LUA)
    servers.append(exe('SR_GameServer', gs_objs))
    # The game server with another main; tests/GameMath.cpp says how to use it.
    math = n.build('link', OUT + '/tests/GameMath',
                   n.cc(['tests/GameMath.cpp'], '-DSR_GAMESERVER ' + game) + gs_objs + main_objs[:1] + base + ['|'] + libs,
                   libs=group)
    for name in ('ItemWire', 'CharacterLoad'):
        exe = n.build('link', OUT + '/tests/' + name,
                      n.cc(['tests/%s.cpp' % name], '-DSR_GAMESERVER ' + game) + gs_objs + main_objs[:1] + base + ['|'] + libs,
                      libs=group)
        result = n.build('test', exe + '.txt', [exe])
        n.lines.append('build %s: phony %s' % (name.lower(), result))
    # A library the game server loads by name. The functions of the platform come from the program.
    exports = OUT + '/pch/GFXFileManager.map'
    write(exports, '{ global: GFXDllCreateObject; GFXDllReleaseObject; GFXFMInfo; local: *; };\n')
    servers.append(n.build('link', OUT + '/bin/libGFXFileManager.so',
                           n.cc(server(targets.GFX), '-fPIC -D_CRT_SECURE_NO_DEPRECATE', 'obj/gfx') + ['|', exports],
                           ldflags='-shared -pthread -Wl,-Bsymbolic -Wl,--wrap=__gxx_personality_v0 '
                                   '-Wl,--version-script=' + exports))
    n.lines += ['build servers: phony ' + ' '.join(servers), 'build lib: phony ' + ' '.join(libs + base), 'build tests: phony ' + ' '.join(tests),
                'build netbench: phony ' + bench, 'build gamemath: phony ' + math,
                'default lib']
    write(OUT + '/build.ninja', '\n'.join(n.lines) + '\n')


main()
