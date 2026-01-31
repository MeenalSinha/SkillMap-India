# Contributing to SkillMap India

Thank you for considering contributing to SkillMap India! This project aims to empower Indian youth with data-driven career guidance.

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in Issues
2. If not, create a new issue with:
   - Clear description of the bug
   - Steps to reproduce
   - Expected vs actual behavior
   - Screenshots if applicable
   - Your environment (OS, Python version, Node version)

### Suggesting Features

1. Check if the feature has already been suggested
2. Create a new issue with:
   - Clear description of the feature
   - Why it would be valuable
   - How it aligns with SDGs 4, 8, and 10
   - Possible implementation approach

### Pull Requests

1. Fork the repository
2. Create a new branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Write or update tests
5. Update documentation
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

### Development Setup

```bash
# Clone your fork
git clone https://github.com/your-username/skillmap-india.git
cd skillmap-india

# Install dependencies
cd backend && pip install -r requirements.txt
cd ../frontend && npm install

# Run tests
cd backend && pytest
cd frontend && npm test

# Start development servers
./start.sh
```

### Code Style

**Python:**
- Follow PEP 8
- Use type hints where possible
- Add docstrings to functions
- Maximum line length: 100 characters

**JavaScript/React:**
- Use ES6+ syntax
- Follow Airbnb style guide
- Use functional components with hooks
- Add JSDoc comments for complex functions

### Commit Messages

- Use clear, descriptive commit messages
- Start with a verb (Add, Fix, Update, Remove)
- Reference issue numbers when applicable

Example:
```
Add explainability feature to recommendations (#123)
Fix API endpoint for regional demand (#124)
Update documentation for deployment (#125)
```

## Priority Areas

We especially welcome contributions in:

1. **Regional Language Support**
   - Hindi, Tamil, Telugu, Marathi, Bengali translations
   - UI/UX for non-English speakers

2. **Offline Capabilities**
   - Progressive Web App features
   - SMS/IVR integration
   - Data caching strategies

3. **Data Sources**
   - Integration with job portal APIs
   - Government employment data connectors
   - MSME hiring trend analysis

4. **Accessibility**
   - Screen reader compatibility
   - Keyboard navigation
   - Color contrast improvements

5. **AI/ML Improvements**
   - Better recommendation algorithms
   - More accurate income predictions
   - Skill demand forecasting

## Code of Conduct

### Our Pledge

We pledge to make participation in this project a harassment-free experience for everyone, regardless of age, body size, disability, ethnicity, gender identity, level of experience, nationality, personal appearance, race, religion, or sexual identity.

### Our Standards

**Positive behavior:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints
- Gracefully accepting constructive criticism
- Focusing on what's best for the community
- Showing empathy towards others

**Unacceptable behavior:**
- Trolling, insulting/derogatory comments
- Public or private harassment
- Publishing others' private information
- Other conduct which could reasonably be considered inappropriate

### Enforcement

Instances of unacceptable behavior may be reported to the project team. All complaints will be reviewed and investigated promptly and fairly.

## Questions?

Feel free to:
- Open an issue for questions
- Join our community discussions
- Email: contribute@skillmapindia.org

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for helping make education and employment more accessible in India! 🇮🇳**
