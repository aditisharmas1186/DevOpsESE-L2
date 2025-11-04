pipeline {
  agent any
  options { timestamps() }
  stages {
    stage("Checkout") { steps { checkout scm } }
    stage("Docker Build") {
      steps {
        dir("weather-monitor") {
          bat "docker build -t weather-monitor ."
        }
      }
    }
    stage("Verify Image") {
      steps {
        bat "docker images | findstr weather-monitor"
      }
    }
  }
  post {
    success { echo "SUCCESS: weather-monitor image built" }
    failure { echo "FAILURE" }
  }
}
