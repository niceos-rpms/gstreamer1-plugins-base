%global         majorminor      1.0

%bcond_with     cdparanoia
%bcond_with     libvisual
%bcond_with     32bit

Name:           gstreamer1-plugins-base
Version:        1.28.0
Release:        1%{?dist}
Summary:        GStreamer base plugins
Summary(ru):    Базовые плагины GStreamer

License:        LGPL-2.1-or-later
URL:            https://gstreamer.freedesktop.org/
Source0:        https://gstreamer.freedesktop.org/src/gst-plugins-base/gst-plugins-base-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  meson >= 0.48.0
BuildRequires:  ninja-build
BuildRequires:  pkgconfig

BuildRequires:  gstreamer1-devel >= %{version}
BuildRequires:  orc-devel >= 0.4.18

# RU: Минимально для headless GL (GBM/EGL) под виртуализацию.
# EN: Minimal dependencies for headless GL (GBM/EGL) for virtualization.
BuildRequires:  graphene-devel
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(epoxy)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(libdrm)

BuildRequires:  gobject-introspection-devel

Requires:       gstreamer1%{?_isa} >= %{version}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description
GStreamer base plug-ins (runtime modules). On minimal virtualization hosts you
usually install only %{name}-libs.

%description -l ru
Базовые плагины GStreamer (runtime-модули). На минимальном хосте виртуализации
обычно достаточно установить только %{name}-libs.

%package        libs
Summary:        GStreamer base runtime libraries
Summary(ru):    Runtime-библиотеки базовых плагинов GStreamer
Requires:       gstreamer1%{?_isa} >= %{version}
Provides:       libgst-plugins1.0 = %{version}-%{release}
Provides:       libgst-plugins1.0%{?_isa} = %{version}-%{release}

%description -n %{name}-libs
Runtime shared libraries from gst-plugins-base (libgst*.so.*). This is the only
package typically needed on minimal virtualization hosts (QEMU/SPICE).

%description -l ru -n %{name}-libs
Runtime-библиотеки из gst-plugins-base (libgst*.so.*). Обычно это единственный
пакет, который нужен на минимальном хосте виртуализации (QEMU/SPICE).

%package        gir
Summary:        GStreamer base introspection data (GIR/typelib)
Summary(ru):    Данные интроспекции GStreamer (GIR/typelib)
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires:       gobject-introspection%{?_isa}

%description -n %{name}-gir
GObject Introspection metadata for gst-plugins-base.

%description -l ru -n %{name}-gir
Метаданные GObject Introspection для gst-plugins-base (GIR/typelib).

# --- tools ---
%package        tools
Summary:        Tools for GStreamer base plugins
Summary(ru):    Инструменты базовых плагинов GStreamer
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-tools
Command-line tools for gst-plugins-base.

%description -l ru -n %{name}-tools
Консольные утилиты для gst-plugins-base.

# --- devel ---
%package        devel
Summary:        Development files for GStreamer base plugins
Summary(ru):    Файлы разработки базовых плагинов GStreamer
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires:       gstreamer1-devel%{?_isa} >= %{version}

%description -n %{name}-devel
Headers, .so symlinks and pkg-config files for development.

%description -l ru -n %{name}-devel
Заголовки, симлинки .so и pkg-config файлы для разработки.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1 -n gst-plugins-base-%{version}

%build
%meson \
    --wrap-mode=nodownload \
    -Dpackage-name='NiceOS GStreamer-plugins-base package' \
    -Dpackage-origin='https://niceos.ru' \
    -Dgl_winsys=auto \
%if %{with cdparanoia}
    -Dcdparanoia=enabled \
%else
    -Dcdparanoia=disabled \
%endif
%if %{with libvisual}
    -Dlibvisual=enabled \
%else
    -Dlibvisual=disabled \
%endif
    -Ddoc=disabled \
    -Dorc=enabled \
    -Dtremor=disabled \
    -Dtests=disabled \
    -Dexamples=disabled
%meson_build

%if %{with 32bit}
%meson32 \
    --wrap-mode=nodownload \
    -Dpackage-name='NiceOS GStreamer-plugins-base package' \
    -Dpackage-origin='https://niceos.ru' \
    -Dgl_winsys=auto \
%if %{with cdparanoia}
    -Dcdparanoia=enabled \
%else
    -Dcdparanoia=disabled \
%endif
%if %{with libvisual}
    -Dlibvisual=enabled \
%else
    -Dlibvisual=disabled \
%endif
    -Ddoc=disabled \
    -Dorc=enabled \
    -Dtremor=disabled \
    -Dtests=disabled \
    -Dexamples=disabled
%meson32_build
%endif

%install
%meson_install
%if %{with 32bit}
%meson32_install
%endif

%find_lang gst-plugins-base-%{majorminor}

find %{buildroot} -type f -name '*.la' -delete

# RU: ldconfig нужен только там, где есть shared libs.
# EN: ldconfig is needed only for packages shipping shared libraries.
%ldconfig_scriptlets -n %{name}-libs

# ---------------- FILE LISTS ----------------

# RU: 1) libs-only: libgst*.so.* + директория gstreamer-%{majorminor}.
# EN: 1) libs-only: libgst*.so.* + gstreamer-%{majorminor} directory.
%files -n %{name}-libs
%{_libdir}/libgstallocators-%{majorminor}.so.*
%{_libdir}/libgstapp-%{majorminor}.so.*
%{_libdir}/libgstaudio-%{majorminor}.so.*
%{_libdir}/libgstfft-%{majorminor}.so.*
%{_libdir}/libgstgl-%{majorminor}.so.*
%{_libdir}/libgstpbutils-%{majorminor}.so.*
%{_libdir}/libgstriff-%{majorminor}.so.*
%{_libdir}/libgstrtp-%{majorminor}.so.*
%{_libdir}/libgstrtsp-%{majorminor}.so.*
%{_libdir}/libgstsdp-%{majorminor}.so.*
%{_libdir}/libgsttag-%{majorminor}.so.*
%{_libdir}/libgstvideo-%{majorminor}.so.*
%dir %{_libdir}/gstreamer-%{majorminor}

# RU: 2) основной пакет: плагины (модули) + словарь + локали/доки.
# EN: 2) main package: plugins (modules) + dict + locales/docs.
%files -f gst-plugins-base-%{majorminor}.lang
%doc NEWS README.md README.static-linking RELEASE
%dir %{_datadir}/gst-plugins-base/%{majorminor}/
%{_datadir}/gst-plugins-base/%{majorminor}/license-translations.dict
%{_libdir}/gstreamer-%{majorminor}/*.so

# RU: 3) GIR/typelib отдельно.
# EN: 3) Split GIR/typelib.
%files -n %{name}-gir
%{_libdir}/girepository-1.0/Gst*.typelib
%{_datadir}/gir-1.0/Gst*.gir

# RU: 4) tools отдельно.
# EN: 4) Split tools.
%files -n %{name}-tools
%{_bindir}/gst-device-monitor-%{majorminor}
%{_bindir}/gst-discoverer-%{majorminor}
%{_bindir}/gst-play-%{majorminor}
%{_mandir}/man1/gst-device-monitor-*
%{_mandir}/man1/gst-discoverer-*
%{_mandir}/man1/gst-play-*

# RU: 5) devel отдельно (headers + .so + pkgconfig + gstglconfig.h).
# EN: 5) Split devel (headers + .so + pkgconfig + gstglconfig.h).
%files -n %{name}-devel
%{_includedir}/gstreamer-%{majorminor}/
%{_libdir}/libgstallocators-%{majorminor}.so
%{_libdir}/libgstapp-%{majorminor}.so
%{_libdir}/libgstaudio-%{majorminor}.so
%{_libdir}/libgstfft-%{majorminor}.so
%{_libdir}/libgstgl-%{majorminor}.so
%{_libdir}/libgstpbutils-%{majorminor}.so
%{_libdir}/libgstriff-%{majorminor}.so
%{_libdir}/libgstrtp-%{majorminor}.so
%{_libdir}/libgstrtsp-%{majorminor}.so
%{_libdir}/libgstsdp-%{majorminor}.so
%{_libdir}/libgsttag-%{majorminor}.so
%{_libdir}/libgstvideo-%{majorminor}.so
%{_libdir}/pkgconfig/*.pc

# RU: gstglconfig.h лежит в libdir, поэтому директории фиксируем явно.
# EN: gstglconfig.h is installed under libdir, so keep directory entries explicit.
%dir %{_libdir}/gstreamer-%{majorminor}/include
%dir %{_libdir}/gstreamer-%{majorminor}/include/gst
%dir %{_libdir}/gstreamer-%{majorminor}/include/gst/gl
%{_libdir}/gstreamer-%{majorminor}/include/gst/gl/gstglconfig.h

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 1.26.9-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
