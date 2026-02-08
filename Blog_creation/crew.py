from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

from crewai import Agent, LLM
import os

# 1. Define the Hugging Face LLM
hf_llm = LLM(
    model="huggingface/meta-llama/Llama-3.1-8B-Instruct", # Replace with your preferred model
    api_key=os.getenv("HF_TOKEN"),
    temperature=0.7
    
)
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

#here we use the python OOP concepts

#here we create the dedicate the class for crew ai and also we need to add the decorator like @CrewBase
#define the class for the crew
@CrewBase
class bolg_creation(): #class name is same as the project name
    agents:list[BaseAgent] #defining the agent
    tasks:list[Task] #list of the task
    #it is similar for all

    #defining the paths of the config files yaml config.path
    agents_config="config/agents.yaml"
    tasks_config="config/tasks.yaml"

   #compile the agents
   #**************AGENTS********
   #when we define the agent we use the @agent decorator
    @agent
    #defining the method same name with agent name 
    #here the order does'nt matter
    def report_generator(self) -> Agent: #this is agent method
        return Agent(
            config=self.agents_config['report_generator'],
            llm=hf_llm,
            verbose=True
        )
    @agent 
    def blog_write(self) -> Agent:
        return Agent(
            config=self.agents_config['blog_write'],
            llm=hf_llm,
            verbose=True
        )
    
    #****************** Defining the taks ##########
    # we need to make the order of the taks is important (it's matter) 
    @task
    def report_task(self) -> Task:
        return Task(
            config=self.tasks_config['report_task']
        )
        
    @task
    def blog_writing_task(self) -> Task:
        return Task(
            config=self.tasks_config['blog_writing_task'],
            #to save its save the output file
            output_file="blog/blog.md" #md mark down
        )
    
    # ********* Defining the crew **************

#we define the @crew

    @crew 
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )




    






 