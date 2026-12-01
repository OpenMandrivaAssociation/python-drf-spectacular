Name:		python-drf-spectacular
Version:	0.29.0
Release:	1
Summary:	Sane and flexible OpenAPI 3 schema generation for Django REST framework
License:	BSD-3-Clause
Group:		Development/Python
URL:		https://github.com/tfranzel/drf-spectacular
Source0:	drf_spectacular-0.29.0.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools)

%description
Sane and flexible OpenAPI 3 schema generation for Django REST framework.

%prep
%setup -q -n drf_spectacular-0.29.0

%files
%license LICENSE
%doc CHANGELOG.rst README.rst
%{python_sitelib}/drf_spectacular
%{python_sitelib}/drf_spectacular-0.29.0.dist-info
