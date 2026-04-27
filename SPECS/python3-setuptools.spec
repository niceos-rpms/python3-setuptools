%global srcname          setuptools
%global python_wheel_dir %{_datadir}/python-wheels
%global python_wheel_name %{srcname}-%{version}-py3-none-any.whl

Name:           python3-setuptools
Version:        80.9.0
Release:        1%{?dist}
Summary:        Utilities to build, distribute, and install Python packages
Summary(ru):    Утилиты для сборки, распространения и установки пакетов Python
License:        MIT
URL:            https://pypi.org/project/setuptools
Source0:        https://pypi.org/packages/source/s/setuptools/%{srcname}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-wheel

Requires:       python3

Provides:       python%{python3_version}dist(setuptools)

%description
python3-setuptools provides a collection of utilities that facilitate building,
distributing and installing Python packages. It extends and replaces distutils,
offering more flexible packaging features for Python projects.

%description -l ru
python3-setuptools — набор инструментов для сборки, распространения и установки
пакетов Python. Он расширяет и заменяет distutils, предоставляя более гибкие
возможности упаковки и распространения Python-проектов.

%package wheel
Summary:        Wheel tools for python3-setuptools
Summary(ru):    Инструменты wheel для python3-setuptools
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-wheel
This subpackage ships the built wheel artifact for setuptools so it can be reused
by builders and offline environments.

%description -l ru -n %{name}-wheel
Подпакет содержит собранный wheel-файл setuptools для повторного использования
на сборочных контурах и в офлайн-средах.

%prep
%autosetup -n %{srcname}-%{version}

%build
%{python3} setup.py bdist_wheel

%install
%py3_install

find %{buildroot}%{python3_sitelib} -type f -name '*.exe' -delete

install -d %{buildroot}%{python_wheel_dir}
install -m 0644 dist/%{python_wheel_name} %{buildroot}%{python_wheel_dir}/%{python_wheel_name}

%check
%{py3_test}

%files
%defattr(-,root,root)
%license LICENSE*
%{python3_sitelib}/*

%files -n %{name}-wheel
%defattr(-,root,root)
%license LICENSE*
%dir %{python_wheel_dir}
%{python_wheel_dir}/%{python_wheel_name}

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 80.9.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
