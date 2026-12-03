%global __python %{__python3}

Name:           http-nbd-transfer
Version:        1.9.0
Release:        2~XCPNG4181.1%{?dist}
Summary:        Set of tools to transfer NBD requests to a HTTP server
License:        GPLv3
URL:            https://github.com/xcp-ng/http-nbd-transfer
Source0:        https://github.com/xcp-ng/http-nbd-transfer/archive/v%{version}/%{name}-%{version}.tar.gz

# Origin: https://github.com/xcp-ng/http-nbd-transfer/pull/23
Patch0: 0001-build-Fix-compilation-flags-override-for-packaging-C.patch

BuildRequires: gcc
BuildRequires: libcurl-devel
BuildRequires: make
BuildRequires: nbdkit-devel
BuildRequires: python3-devel
BuildRequires: python3-setuptools

Requires: libcurl
Requires: nbd
Requires: nbdkit
Requires: python3

%description
Set of tools to transfer NBD requests to a HTTP server.

%package tests
Summary:        Test suite for http-nbd-transfer
Requires:       %{name} = %{version}-%{release}
%if 0%{?xcpng} < 9
Requires:       python36-pytest
%else
Requires:       python3-pytest
%endif
Requires:       lsof

%description tests
Test suite for http-nbd-transfer tools, it requires root privileges and uses NBD kernel module.

Usage:
$ pytest-3 /usr/share/http-nbd-transfer/tests/


%prep
%autosetup -p1

%build
%make_build
PYTHON=%{__python3} %{__python3} ./setup.py build

%check
echo "warning: Skip tests (because root is required), rely on %{name}-tests at integration time"
# pytest3 tests

%install
%make_install PREFIX=%{_prefix}
PYTHON=%{__python3} %{__python3} ./setup.py install --single-version-externally-managed -O1 --root=%{buildroot} --record=INSTALLED_FILES
%make_install PREFIX=%{_prefix} install-tests
# Files under /usr/share are not byte-compiled automatically by rpm 4.19: do it explicitly
%py_byte_compile %{__python3} %{buildroot}%{_datadir}/%{name}/tests


%files -f INSTALLED_FILES
%{_libdir}/nbdkit/plugins/nbdkit-multi-http-plugin.so

%files tests
%{_datadir}/%{name}/pytest.ini
%{_datadir}/%{name}/tests/__init__.py
%{_datadir}/%{name}/tests/conftest.py
%{_datadir}/%{name}/tests/test_mirroring.py
%{_datadir}/%{name}/tests/test_requests.py
%{_datadir}/%{name}/tests/__pycache__/__init__.cpython-*.pyc
%{_datadir}/%{name}/tests/__pycache__/conftest.cpython-*.pyc
%{_datadir}/%{name}/tests/__pycache__/test_mirroring.cpython-*.pyc
%{_datadir}/%{name}/tests/__pycache__/test_requests.cpython-*.pyc

%changelog
* Thu Dec 03 2026 Philippe Coval <philippe.coval@vates.tech> - 1.9.0-2
- Adapt for XCP-ng 9, Fix debugsource packaging using macros

* Thu Dec 03 2026 Ronan Abhamon <ronan.abhamon@vates.tech> - 1.9.0-1
- Drop python 2 support
- Use HTTP/1.1
- Use multithreaded server
- Modernize code (type annotations, rules, ...)
- Improve commmunication performance
- Add more checks + fixes in plugin communication

* Thu Oct 29 2026 Philippe Coval <philippe.coval@vates.tech> - 1.8.0-1
- New release:
  - chore: release 1.8.0
  - feat(tests): modernize test process
  - fix(docs): use nbd-http-server not nbd-server (wrong doc)
- Add tests subpackage (used for validation purpose).

* Thu Jul 10 2025 Mathieu Labourier <mathieu.labourier@vates.tech> - 1.7.0-1
- Fix missing import exceptions in log files.
- Fix a potential HA startup failure with LINSTOR.

* Tue Jun 17 2025 Mathieu Labourier <mathieu.labourier@vates.tech> - 1.6.0-1
- Reduce logs by adding a debug log feature

* Tue Nov 19 2024 Ronan Abhamon <ronan.abhamon@vates.tech> - 1.5.0-1
- Prevent stacktrace during SIGTERM signal and open_device call
- Robustify nbdkit startup: always wait for sockpath to be created
- Handle broken pipe errors for python 3
- Fix nbdkit plugin location for python 3
- Don't force stdout/stderr flush
- Fix libs import using underscores instead of dashes

* Wed Jul 31 2024 Ronan Abhamon <ronan.abhamon@vates.tech> - 1.4.0-1
- Try to open device and start HTTP server before notifying the user
- Install pyc and pyo files

* Wed Jul 12 2023 Ronan Abhamon <ronan.abhamon@vates.fr> - 1.3.0-1
- Handle invalid buffer usage in nbdkit plugin
- Compatible with both versions of Python: 2 and 3

* Fri Feb 17 2023 Ronan Abhamon <ronan.abhamon@vates.fr> - 1.2.0-1
- Remove open/close calls to read/write disk

* Mon Jan 09 2023 Ronan Abhamon <ronan.abhamon@vates.fr> - 1.1.0-1
- HTTP server can reuse binding address now
- Notify when HTTP server is ready
- Better error handling and command logs
- SIGTERM can be safely sent to NBD server

* Tue May 03 2022 Ronan Abhamon <ronan.abhamon@vates.fr> - 1.0.0-1
- Initial package
