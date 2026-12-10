# YouTube Playlist Vault
A small, self-hosted application, designed to provide a central unified interface, for organizing, filtering and searching videos from personal YouTube playlists and subscriber channels.
The goal is to make video and subscription discovery and organization much easier by using tags, creators, duration and the available metadata, while allowing tag enhancement by connecting the app to an LLM.

## Status
The project is under development and subject to change. Functionality, stack choices and architecture are subject to change.

## Stack
- Python
- SQLite3
- YouTube Data API

- **Planned**
  - HTML
  - CSS
  - JS

## Stack and Architecture justifications
During the initial planning, I explored many technologies and frameworks, for example Django.
However, I chose to start framework free, relying only on libraries when necessary.

While frameworks can potentially accelerate development and provide tested solutions, they also introduce a lot of abstractions over underlying mechanisms.
One of my objectives in this project is to understand and gain a better grasp of such mechanisms before I relying on abstractions, particularly in areas like persistence layer, application structure, architecture and API integration.
This approach carries some important trade offs, like potentially more development effort and time, however a refactoring introducing frameworks in the future is not out of the question.
Since the app is small scale I chose a monolithic architecture.

## Development Approach
This application started as a hobby project, addressing a personal need, but it later also became an opportunity to test and develop my software engineering skills.
The project is designed and implemented independently, without AI generated code. I limited use of AI to conceptual research and explanations rather than outsourcing implementation or architectural desition making.

The objective is to build a functional application using my current knowledge, find gaps in my understanding though the experience, and progressively improve knoledge and the app itself.
Rather than pursuing a perfect architecture, I aim to develop a working solution, while iterating on improvements as I advance.

## Current Implementation
An incomplete Python backend with rough persistence and controller layers working, missing business logic.
Next steps will be to add unit tests, finish basic services, and have a working backend with API layer prepared for the frontend.
