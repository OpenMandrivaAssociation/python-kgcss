Name:		python-kgcss
Version:	1.5.0
Release:	1
Summary:	CSS parser, object model and Selectors Level 4 matching
License:	BSD-3-Clause
Group:		Development/Python
URL:		https://github.com/kovidgoyal/kgcss
Source0:	https://files.pythonhosted.org/packages/d0/52/3c281c8b37348ecf4e8fe1d96f417a42a40b3bbff1226121cd5e177d0b4d/kgcss-%{version}.tar.gz

BuildSystem:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)

%description
kgcss parses CSS, keeps a mutable object model, serializes it, and
matches Selectors Level 4. The tokenizer and parser are a C99
extension. Calibre 9.21 uses it instead of css-parser.

%check
export PYTHONPATH=%{buildroot}%{python_sitearch}
%__python -c 'import kgcss; sheet = kgcss.parse_stylesheet("p.x { color: red }"); assert "red" in sheet.css_text'

%files
%doc README.md
%license LICENSE
%{python_sitearch}/kgcss
%{python_sitearch}/kgcss-%{version}.dist-info
