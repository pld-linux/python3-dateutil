#
# Conditional build:
%bcond_without	tests	# unit tests

%define		module	dateutil
Summary:	Extensions to the standard Python datetime module
Summary(pl.UTF-8):	Rozszerzenia modułu datetime języka Python
Name:		python3-%{module}
Version:	4.0.0
Release:	1
License:	BSD
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/python-dateutil/
Source0:	https://files.pythonhosted.org/packages/source/p/python-dateutil/python_dateutil-%{version}.tar.gz
# Source0-md5:	402c495072d1d3a34ad4bde93e773892
URL:		https://github.com/dateutil/dateutil
BuildRequires:	python3-build
BuildRequires:	python3-hatch-fancy-pypi-readme >= 24.1
BuildRequires:	python3-hatch-vcs >= 0.4
BuildRequires:	python3-hatchling >= 1.27
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.11
%if %{with tests}
BuildRequires:	python3-freezegun
BuildRequires:	python3-hypothesis >= 3.30
BuildRequires:	python3-pytest >= 6.0
BuildRequires:	python3-pytest-cov >= 2.0.0
BuildRequires:	python3-pytest-xdist >= 3.2.0
BuildRequires:	python3-tzdata
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
Requires:	python3-modules >= 1:3.11
Suggests:	tzdata
Suggests:	tzdata-zoneinfo
Provides:	python3-dateutil-zoneinfo = %{version}-%{release}
Obsoletes:	python3-dateutil-zoneinfo < 3
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The dateutil module provides powerful extensions to the standard
datetime module. Allows:
- computing of relative deltas (next month, next year, next monday,
  last week of month, etc),
- computing of dates based on very flexible recurrence rules, using a
  superset of the iCalendar specification,
- parsing of RFC strings,
- generic parsing of dates in almost any string format.

%description -l pl.UTF-8
Moduł dateutil jest potężnym rozszerzeniem standardowego modułu
datetime. Pozwala na:
- obliczanie względnych różnic (następny miesiąc, rok, poniedziałek,
  ostatni tydzień miesiąca itp.),
- obliczanie dat w oparciu o bardzo elastyczne reguły powtarzania, z
  użyciem nadzbioru specyfikacji iCalendar,
- analizę łańcuchów znakowych RFC,
- analizę dat w prawie każdym formacie.

%prep
%setup -q -n python_dateutil-%{version}

%build
%py3_build_pyproject

%if %{with tests}
%{__python3} -m zipfile -e build-3/*.whl build-3-test
# test_gettz_local_abbreviation_without_time_zone_data fails when local timezone is UTC
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTEST_PLUGINS=pytest_cov.plugin,xdist.plugin \
PYTHONPATH=$(pwd)/build-3-test \
TZ=EST5EDT \
%{__python3} -m pytest -n %{__jobs} --dist worksteal tests
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc AUTHORS.md LICENSE NEWS README.rst
%{py3_sitescriptdir}/dateutil
%{py3_sitescriptdir}/python_dateutil-%{version}.dist-info
