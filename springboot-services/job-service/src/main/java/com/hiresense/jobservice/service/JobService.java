package com.hiresense.jobservice.service;

import com.hiresense.jobservice.dto.JobDto;
import com.hiresense.jobservice.model.JobPosting;
import com.hiresense.jobservice.repository.JobRepository;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class JobService {

    private final JobRepository repository;

    public JobService(JobRepository repository) {
        this.repository = repository;
    }

    public JobDto createJob(JobDto dto) {
        JobPosting posting = new JobPosting();
        posting.setTitle(dto.getTitle());
        posting.setDescription(dto.getDescription());
        posting.setLocation(dto.getLocation());
        JobPosting saved = repository.save(posting);
        return new JobDto(saved.getId(), saved.getTitle(), saved.getDescription(), saved.getLocation());
    }

    public JobDto getJob(Long id) {
        return repository.findById(id)
                .map(posting -> new JobDto(posting.getId(), posting.getTitle(), posting.getDescription(), posting.getLocation()))
                .orElse(null);
    }

    public List<JobDto> searchJobs(String query) {
        return repository.findByTitleContainingIgnoreCaseOrDescriptionContainingIgnoreCase(query, query).stream()
                .map(posting -> new JobDto(posting.getId(), posting.getTitle(), posting.getDescription(), posting.getLocation()))
                .collect(Collectors.toList());
    }
}
